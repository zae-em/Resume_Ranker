"""
Resume Ranking Pipeline
Orchestrates the complete resume screening and ranking process.
"""

import argparse
import json
from pathlib import Path
from typing import List, Dict, Optional
import pandas as pd
from rich.console import Console
from rich.table import Table

from resume_parser import ResumeParser
from name_extractor import extract_candidate_name
from skill_extractor import SkillExtractor
from semantic_ranker import SemanticRanker, normalize_scores


class ResumeRankingPipeline:
    """Complete pipeline for parsing, scoring, and ranking resumes."""

    SEMANTIC_WEIGHT = 0.7
    SKILL_WEIGHT = 0.3

    def __init__(
        self,
        spacy_model: str = 'en_core_web_sm',
        embedding_model: str = 'all-MiniLM-L6-v2'
    ):
        """
        Initialize the pipeline.

        Args:
            spacy_model: spaCy model name for NER
            embedding_model: Sentence transformer model name
        """
        print("Initializing Resume Ranking Pipeline...")
        self.parser = ResumeParser()
        self.skill_extractor = SkillExtractor(model_name=spacy_model)
        self.ranker = SemanticRanker(model_name=embedding_model)
        self.nlp = self.skill_extractor.nlp
        self.console = Console()

    def load_job_description(self, jd_path: str) -> str:
        """Load job description from file."""
        with open(jd_path, 'r', encoding='utf-8') as f:
            return f.read()

    def run(
        self,
        resumes_folder: str,
        job_description: str,
        output_path: Optional[str] = None
    ) -> pd.DataFrame:
        """
        Run the complete pipeline.

        Args:
            resumes_folder: Path to folder containing resumes
            job_description: Job description text or path to JD file
            output_path: Optional path to save results CSV

        Returns:
            DataFrame with ranked results
        """
        # Load job description
        if Path(job_description).exists():
            jd_text = self.load_job_description(job_description)
            jd_source = job_description
        else:
            jd_text = job_description
            jd_source = "provided text"

        print(f"\nUsing job description from: {jd_source}")
        print(f"Job description length: {len(jd_text)} characters\n")

        # Extract skills from JD
        jd_skills = self.skill_extractor.get_skill_summary(jd_text)
        print(f"Found {jd_skills.get('total', 0)} skills in job description")

        # Set job description for semantic ranking
        self.ranker.set_job_description(jd_text)

        # Parse resumes
        print(f"\nParsing resumes from: {resumes_folder}")
        parsed_resumes = self.parser.parse_multiple_resumes(resumes_folder)
        print(f"Parsed {len(parsed_resumes)} resume(s)\n")

        # Process each resume
        results = []

        for resume in parsed_resumes:
            if resume.get('error'):
                results.append({
                    'Rank': None,
                    'Filename': resume['filename'],
                    'Candidate Name': 'Error',
                    'Semantic Score': 0.0,
                    'Semantic %': 0.0,
                    'Skill Score': 0.0,
                    'Skill %': 0.0,
                    'Final Score': 0.0,
                    'Final %': 0.0,
                    'Matched Skills': 0,
                    'Matched Skills List': '',
                    'Error': resume['error']
                })
                continue

            raw_text = resume['raw_text']
            filename = resume['filename']

            # Extract candidate name using improved extractor
            candidate_name = extract_candidate_name(raw_text, self.nlp)

            # Compute semantic similarity
            semantic_score = self.ranker.compute_similarity(raw_text)

            # Extract and match skills
            skill_score, matched_skills = self.skill_extractor.get_skill_match_score(
                raw_text, jd_text
            )

            # Flatten matched skills for display
            all_matched = []
            for category, skills in matched_skills.items():
                if skills:
                    all_matched.extend(skills)

            # Calculate final weighted score
            final_score = (
                self.SEMANTIC_WEIGHT * semantic_score +
                self.SKILL_WEIGHT * skill_score
            )

            results.append({
                'Rank': None,
                'Filename': filename,
                'Candidate Name': candidate_name,
                'Semantic Score': round(semantic_score, 4),
                'Semantic %': round(semantic_score * 100, 2),
                'Skill Score': round(skill_score, 4),
                'Skill %': round(skill_score * 100, 2),
                'Final Score': round(final_score, 4),
                'Final %': round(final_score * 100, 2),
                'Matched Skills': len(all_matched),
                'Matched Skills List': ', '.join(sorted(set(all_matched))),
                'Error': None
            })

        # Sort by final score and assign ranks
        results.sort(key=lambda x: x['Final Score'], reverse=True)

        for idx, result in enumerate(results, 1):
            if result['Error'] is None:
                result['Rank'] = idx

        # Create DataFrame
        df = pd.DataFrame(results)

        # Save to CSV if requested
        if output_path:
            df.to_csv(output_path, index=False)
            print(f"\nResults saved to: {output_path}")

        return df

    def display_results(self, df: pd.DataFrame) -> None:
        """Display results in a formatted table."""
        table = Table(title="Resume Ranking Results")

        table.add_column("Rank", style="cyan", width=6)
        table.add_column("Candidate", style="green", width=20)
        table.add_column("Semantic %", style="blue", width=12)
        table.add_column("Skill %", style="yellow", width=10)
        table.add_column("Final %", style="red", width=10)
        table.add_column("Matched Skills", style="magenta", width=15)

        for _, row in df.iterrows():
            if row['Error']:
                table.add_row(
                    "-",
                    row['Filename'][:20],
                    "ERROR",
                    "-",
                    "-",
                    row['Error'][:30] + "..."
                )
            else:
                skills_display = row['Matched Skills List'][:40] + "..." if len(row['Matched Skills List']) > 40 else row['Matched Skills List']

                table.add_row(
                    str(row['Rank']),
                    f"{row['Candidate Name'][:18]}",
                    f"{row['Semantic %']}%",
                    f"{row['Skill %']}%",
                    f"{row['Final %']}%",
                    f"{row['Matched Skills']} skills"
                )

        self.console.print(table)

        # Print formula explanation
        self.console.print(
            f"\n[dim]Scoring Formula: Final = {self.SEMANTIC_WEIGHT} × Semantic + {self.SKILL_WEIGHT} × Skills[/dim]"
        )


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Resume Screening and Ranking System'
    )
    parser.add_argument(
        '--jd',
        type=str,
        required=True,
        help='Path to job description file or job description text'
    )
    parser.add_argument(
        '--resumes',
        type=str,
        required=True,
        help='Path to folder containing resume files'
    )
    parser.add_argument(
        '--output',
        type=str,
        default='results.csv',
        help='Path to save results CSV (default: results.csv)'
    )
    parser.add_argument(
        '--spacy-model',
        type=str,
        default='en_core_web_sm',
        help='spaCy model to use (default: en_core_web_sm)'
    )
    parser.add_argument(
        '--embedding-model',
        type=str,
        default='all-MiniLM-L6-v2',
        help='Sentence transformer model (default: all-MiniLM-L6-v2)'
    )
    parser.add_argument(
        '--no-display',
        action='store_true',
        help='Skip rich table display'
    )

    args = parser.parse_args()

    # Initialize and run pipeline
    pipeline = ResumeRankingPipeline(
        spacy_model=args.spacy_model,
        embedding_model=args.embedding_model
    )

    df = pipeline.run(
        resumes_folder=args.resumes,
        job_description=args.jd,
        output_path=args.output
    )

    if not args.no_display:
        pipeline.display_results(df)

    print(f"\nTop 3 Candidates:")
    for i, row in df.head(3).iterrows():
        print(f"  {row['Rank']}. {row['Candidate Name']} - {row['Final %']}%")


if __name__ == '__main__':
    main()
