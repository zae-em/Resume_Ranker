"""
Resume Parser Module
Extracts text and sections from PDF, DOCX, and TXT resumes.
"""

import os
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import docx
from docx import Document
import pdfplumber


class ResumeParser:
    """Parse resumes from PDF, DOCX, and TXT formats."""

    SUPPORTED_FORMATS = {'.pdf', '.docx', '.txt'}

    def __init__(self):
        self.section_keywords = {
            'education': ['education', 'academic', 'university', 'college', 'degree', 'bachelor', 'master', 'phd'],
            'experience': ['experience', 'employment', 'work history', 'professional', 'career', 'job'],
            'skills': ['skills', 'technologies', 'technical', 'competencies', 'proficient', 'expertise'],
            'projects': ['projects', 'portfolio', 'applications', 'developed'],
            'certifications': ['certification', 'certified', 'certificate', 'credentials'],
            'summary': ['summary', 'profile', 'objective', 'about', 'intro']
        }

    def parse_resume(self, file_path: str) -> Dict:
        """
        Parse a resume file and extract text and sections.

        Args:
            file_path: Path to the resume file (PDF or DOCX)

        Returns:
            Dictionary containing:
                - raw_text: Full text of the resume
                - sections: Dictionary of extracted sections
                - filename: Name of the file
                - error: Error message if parsing failed
        """
        path = Path(file_path)

        if not path.exists():
            return {
                'raw_text': '',
                'sections': {},
                'filename': path.name,
                'error': f'File not found: {file_path}'
            }

        if path.suffix.lower() not in self.SUPPORTED_FORMATS:
            return {
                'raw_text': '',
                'sections': {},
                'filename': path.name,
                'error': f'Unsupported format: {path.suffix}. Supported: {self.SUPPORTED_FORMATS}'
            }

        try:
            if path.suffix.lower() == '.pdf':
                text = self._parse_pdf(file_path)
            elif path.suffix.lower() == '.docx':
                text = self._parse_docx(file_path)
            else:  # .txt
                text = self._parse_txt(file_path)

            if not text or len(text.strip()) < 10:
                return {
                    'raw_text': text,
                    'sections': {},
                    'filename': path.name,
                    'error': 'Extracted text is too short or empty'
                }

            sections = self._extract_sections(text)

            return {
                'raw_text': text,
                'sections': sections,
                'filename': path.name,
                'error': None
            }

        except Exception as e:
            return {
                'raw_text': '',
                'sections': {},
                'filename': path.name,
                'error': f'Parsing error: {str(e)}'
            }

    def _parse_pdf(self, file_path: str) -> str:
        """Extract text from PDF using pdfplumber."""
        text_parts = []

        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text_parts.append(page_text)
        except Exception as e:
            raise Exception(f'PDF parsing failed: {str(e)}')

        return '\n'.join(text_parts)

    def _parse_docx(self, file_path: str) -> str:
        """Extract text from DOCX using python-docx."""
        try:
            doc = Document(file_path)
            text_parts = []

            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text_parts.append(paragraph.text)

            # Also extract text from tables
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        if cell.text.strip():
                            text_parts.append(cell.text)

            return '\n'.join(text_parts)

        except Exception as e:
            raise Exception(f'DOCX parsing failed: {str(e)}')

    def _parse_txt(self, file_path: str) -> str:
        """Extract text from plain text file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except UnicodeDecodeError:
            # Try with different encoding
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    return f.read()
            except Exception as e:
                raise Exception(f'TXT parsing failed: {str(e)}')
        except Exception as e:
            raise Exception(f'TXT parsing failed: {str(e)}')

    def _extract_sections(self, text: str) -> Dict[str, str]:
        """
        Extract resume sections based on keywords.

        Args:
            text: Full resume text

        Returns:
            Dictionary mapping section names to their content
        """
        lines = text.split('\n')
        sections = {section: [] for section in self.section_keywords.keys()}

        current_section = 'other'
        sections['other'] = []

        for line in lines:
            line_lower = line.lower().strip()

            # Check if this line is a section header
            found_section = None
            for section, keywords in self.section_keywords.items():
                if any(keyword in line_lower for keyword in keywords):
                    # Only treat as header if line is short and likely a title
                    if len(line) < 60 and line == line.upper() or line.endswith(':'):
                        found_section = section
                        break

            if found_section:
                current_section = found_section
            elif line.strip():
                sections[current_section].append(line)

        # Convert lists to strings
        return {k: '\n'.join(v) for k, v in sections.items() if v}

    def parse_multiple_resumes(self, folder_path: str) -> List[Dict]:
        """
        Parse all resumes in a folder.

        Args:
            folder_path: Path to folder containing resume files

        Returns:
            List of parsed resume dictionaries
        """
        folder = Path(folder_path)

        if not folder.exists():
            raise FileNotFoundError(f'Folder not found: {folder_path}')

        resume_files = [
            f for f in folder.iterdir()
            if f.is_file() and f.suffix.lower() in self.SUPPORTED_FORMATS
        ]

        if not resume_files:
            raise ValueError(f'No supported resume files found in {folder_path}')

        results = []
        for file_path in resume_files:
            result = self.parse_resume(str(file_path))
            results.append(result)

        return results


def extract_candidate_name(text: str, nlp) -> Optional[str]:
    """
    Extract candidate name from resume using spaCy NER.

    Args:
        text: Resume text
        nlp: spaCy NLP model

    Returns:
        Extracted name or None
    """
    # Look at first 200 characters where name usually appears
    header_text = text[:500]

    try:
        doc = nlp(header_text)

        # Find the first PERSON entity
        for ent in doc.ents:
            if ent.label_ == 'PERSON' and len(ent.text.split()) >= 2:
                return ent.text.strip()

    except Exception:
        pass

    return None
