"""
Semantic Ranker Module
Uses sentence transformers to compute semantic similarity between resumes and job descriptions.
"""

from typing import List, Dict, Tuple
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import torch


class SemanticRanker:
    """Rank resumes based on semantic similarity to job description."""

    def __init__(self, model_name: str = 'all-MiniLM-L6-v2', device: str = None):
        """
        Initialize the semantic ranker.

        Args:
            model_name: HuggingFace model name (default: all-MiniLM-L6-v2)
            device: Device to run model on ('cuda', 'cpu', or None for auto)
        """
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        print(f"Loading sentence transformer model '{model_name}' on {self.device}...")

        try:
            self.model = SentenceTransformer(model_name, device=self.device)
        except Exception as e:
            raise RuntimeError(
                f"Failed to load model '{model_name}': {str(e)}\n"
                "Make sure you have internet connection for first-time download."
            )

        self.job_description_embedding = None
        self.job_description_text = None

    def encode_text(self, text: str) -> np.ndarray:
        """
        Encode text into an embedding vector.

        Args:
            text: Input text

        Returns:
            Embedding vector as numpy array
        """
        if not text or not text.strip():
            raise ValueError("Cannot encode empty text")

        return self.model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False
        )

    def set_job_description(self, job_description: str) -> None:
        """
        Set and encode the job description.

        Args:
            job_description: Job description text
        """
        if not job_description or len(job_description.strip()) < 20:
            raise ValueError("Job description is too short")

        self.job_description_text = job_description
        self.job_description_embedding = self.encode_text(job_description)

    def compute_similarity(self, text: str) -> float:
        """
        Compute cosine similarity between text and job description.

        Args:
            text: Text to compare (resume content)

        Returns:
            Similarity score between 0 and 1
        """
        if self.job_description_embedding is None:
            raise ValueError("Job description not set. Call set_job_description() first.")

        if not text or not text.strip():
            return 0.0

        text_embedding = self.encode_text(text)

        # Compute cosine similarity
        similarity = cosine_similarity(
            self.job_description_embedding.reshape(1, -1),
            text_embedding.reshape(1, -1)
        )[0][0]

        return float(similarity)

    def rank_resumes(
        self,
        resumes: List[Dict[str, str]]
    ) -> List[Dict]:
        """
        Rank multiple resumes by semantic similarity.

        Args:
            resumes: List of dictionaries with 'filename' and 'raw_text' keys

        Returns:
            List of dictionaries with ranking information
        """
        if self.job_description_embedding is None:
            raise ValueError("Job description not set. Call set_job_description() first.")

        results = []

        for resume in resumes:
            filename = resume.get('filename', 'Unknown')
            raw_text = resume.get('raw_text', '')

            similarity = self.compute_similarity(raw_text)

            results.append({
                'filename': filename,
                'semantic_score': similarity,
                'semantic_percentage': round(similarity * 100, 2),
                'raw_text': raw_text,
                'error': resume.get('error')
            })

        # Sort by semantic score descending
        results.sort(key=lambda x: x['semantic_score'], reverse=True)

        # Add ranks
        for idx, result in enumerate(results, 1):
            result['semantic_rank'] = idx

        return results

    def batch_encode(self, texts: List[str]) -> np.ndarray:
        """
        Encode multiple texts in batch for efficiency.

        Args:
            texts: List of texts to encode

        Returns:
            Array of embedding vectors
        """
        if not texts:
            return np.array([])

        return self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False,
            batch_size=32
        )

    def compute_similarity_matrix(
        self,
        resumes: List[str],
        job_description: str
    ) -> np.ndarray:
        """
        Compute similarity matrix for all resumes at once.

        Args:
            resumes: List of resume texts
            job_description: Job description text

        Returns:
            Array of similarity scores
        """
        jd_embedding = self.encode_text(job_description)
        resume_embeddings = self.batch_encode(resumes)

        similarities = cosine_similarity(
            jd_embedding.reshape(1, -1),
            resume_embeddings
        )[0]

        return similarities


def normalize_scores(scores: List[float]) -> List[float]:
    """
    Normalize scores to 0-1 range.

    Args:
        scores: List of raw scores

    Returns:
        Normalized scores
    """
    if not scores:
        return []

    scores = np.array(scores)
    min_val, max_val = scores.min(), scores.max()

    if max_val == min_val:
        return [0.5] * len(scores)

    normalized = (scores - min_val) / (max_val - min_val)
    return normalized.tolist()
