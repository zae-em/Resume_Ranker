"""
Improved Name Extractor for Resumes
Better distinguishes candidate names from other names (instructors, references, etc.)
"""

import re
from typing import Optional
import spacy


class ResumeNameExtractor:
    """
    Extracts the candidate's name from a resume using multiple strategies.
    """

    # Words that suggest a name is NOT the candidate
    EXCLUSION_WORDS = {
        'instructor', 'professor', 'teacher', 'lecturer', 'ta', 'teaching assistant',
        'under', 'supervised by', 'mentor', 'advisor', 'guided by', 'course by',
        'reference', 'recommended by', 'reported to', 'manager', 'supervisor',
        'team lead', 'lead by', 'under the guidance', 'trained by'
    }

    # Patterns that suggest this IS the candidate name
    INCLUSION_PATTERNS = [
        r'^[A-Z][a-z]+ [A-Z][a-z]+',  # First Last at line start
        r'^[A-Z][a-z]+ [A-Z]\. [A-Z][a-z]+',  # First M. Last
        r'^[A-Z][a-z]+ [A-Z][a-z]+ [A-Z][a-z]+',  # First Middle Last
        r'^[A-Z][A-Z\s]+$',  # All caps name
    ]

    # Contact patterns that often appear near the name
    CONTACT_PATTERNS = [
        r'email', 'e-mail', 'mail', 'phone', 'mobile', 'cellular',
        'linkedin', 'github', 'portfolio', 'website', 'url',
        'address', 'location', 'contact'
    ]

    def __init__(self, nlp):
        """
        Initialize the name extractor.

        Args:
            nlp: spaCy NLP model
        """
        self.nlp = nlp

    def extract_name(self, text: str) -> str:
        """
        Extract the candidate's name from resume text.

        Args:
            text: Full resume text

        Returns:
            Extracted name or "Unknown"
        """
        # Strategy 1: Look at the very beginning (first 3 lines)
        name = self._extract_from_header(text)
        if name and self._is_likely_candidate_name(name, text[:500]):
            return name

        # Strategy 2: Use NER with better filtering
        name = self._extract_with_ner(text)
        if name:
            return name

        # Strategy 3: Pattern matching on early lines
        name = self._extract_with_patterns(text)
        if name:
            return name

        return "Unknown"

    def _extract_from_header(self, text: str) -> Optional[str]:
        """Extract name from the very beginning of the resume."""
        lines = text.split('\n')

        # Check first 5 lines
        for i, line in enumerate(lines[:5]):
            line = line.strip()

            # Skip empty lines or very long lines
            if not line or len(line) > 60:
                continue

            # Skip lines that look like section headers
            if any(keyword in line.lower() for keyword in
                   ['summary', 'experience', 'education', 'skills', 'objective']):
                break

            # Try to extract name from this line
            if self._looks_like_name_line(line):
                return self._clean_name(line)

        return None

    def _extract_with_ner(self, text: str) -> Optional[str]:
        """Extract name using spaCy NER with filtering."""
        # Look at first 1000 characters
        header_text = text[:1000]

        try:
            doc = self.nlp(header_text)
            person_entities = []

            # Find all PERSON entities
            for ent in doc.ents:
                if ent.label_ == 'PERSON':
                    person_entities.append({
                        'text': ent.text.strip(),
                        'start': ent.start_char,
                        'end': ent.end_char
                    })

            # Filter and score each potential name
            scored_names = []
            for entity in person_entities:
                name = entity['text']
                if len(name.split()) >= 2:  # At least first + last
                    score = self._score_name_likelihood(name, entity['start'], header_text)
                    if score > 0:
                        scored_names.append((name, score, entity['start']))

            # Return the highest-scoring name (earliest if tied)
            if scored_names:
                scored_names.sort(key=lambda x: (-x[1], x[2]))
                return scored_names[0][0]

        except Exception:
            pass

        return None

    def _extract_with_patterns(self, text: str) -> Optional[str]:
        """Extract name using regex patterns."""
        lines = text.split('\n')

        for line in lines[:10]:
            line = line.strip()

            for pattern in self.INCLUSION_PATTERNS:
                match = re.match(pattern, line, re.IGNORECASE)
                if match:
                    name = match.group(0)
                    if self._looks_like_name_line(name):
                        return self._clean_name(name)

        return None

    def _score_name_likelihood(self, name: str, position: int, context: str) -> float:
        """
        Score how likely a name is to be the candidate's name.

        Higher score = more likely to be the candidate.
        """
        score = 0

        # Bonus for being at the very beginning
        if position < 100:
            score += 10
        elif position < 300:
            score += 5

        # Get context around the name
        context_start = max(0, position - 50)
        context_end = min(len(context), position + len(name) + 50)
        local_context = context[context_start:context_end].lower()

        # Penalize if near exclusion words
        for exclusion in self.EXCLUSION_WORDS:
            if exclusion in local_context:
                score -= 20
                break

        # Bonus if near contact info (candidate names usually are)
        for contact in self.CONTACT_PATTERNS:
            if contact in local_context:
                score += 3

        # Bonus for common name structures
        if re.match(r'^[A-Z][a-z]+ [A-Z][a-z]+$', name):
            score += 5
        elif re.match(r'^[A-Z][a-z]+ [A-Z]\. [A-Z][a-z]+$', name):
            score += 3

        return max(0, score)

    def _is_likely_candidate_name(self, name: str, context: str) -> bool:
        """Check if a name is likely the candidate's name."""
        context_lower = context.lower()

        # Check if near exclusion words
        for exclusion in self.EXCLUSION_WORDS:
            if exclusion in context_lower:
                return False

        # Basic format check
        if not re.match(r'^[A-Za-z\s\-\.]{2,50}$', name):
            return False

        # Must have at least 2 parts (first + last)
        if len(name.split()) < 2:
            return False

        return True

    def _looks_like_name_line(self, line: str) -> bool:
        """Check if a line looks like it contains a name."""
        # Remove common suffixes
        line = re.sub(r'\s*[\|\-•]\s*.*$', '', line)  # Remove anything after |, -, •
        line = re.sub(r'\s*\|\s*.*$', '', line)

        # Should be reasonably short
        if len(line) > 60 or len(line) < 2:
            return False

        # Should not be all lowercase
        if line.islower():
            return False

        # Should not contain sentences
        if '.' in line and not re.match(r'.*\s[A-Z]\.\s*.*', line):
            return False

        # Should look like a name
        name_pattern = r'^[A-Z][a-zA-Z\s\-\.]{1,50}$'
        if re.match(name_pattern, line.strip()):
            return True

        return False

    def _clean_name(self, name: str) -> str:
        """Clean up the extracted name."""
        # Remove common artifacts
        name = re.sub(r'^[\|\-•\s]+', '', name)
        name = re.sub(r'[\|\-•\s]+$', '', name)
        name = re.sub(r'\s*\|\s*.*$', '', name)  # Remove pipe and everything after
        name = re.sub(r'\s*-\s*.*$', '', name)  # Remove dash and everything after

        # Clean up extra whitespace
        name = ' '.join(name.split())

        return name.strip()


def extract_candidate_name(text: str, nlp) -> str:
    """
    Extract candidate name from resume using improved extraction.

    Args:
        text: Resume text
        nlp: spaCy NLP model

    Returns:
        Extracted name or "Unknown"
    """
    extractor = ResumeNameExtractor(nlp)
    return extractor.extract_name(text)
