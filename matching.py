
from typing import List, Dict, Tuple
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load a compact, widely-available model (no API keys required)
# Cached by sentence-transformers on first run.
_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

class Embedder:
    def __init__(self, model_name: str = _MODEL_NAME):
        self.model = SentenceTransformer(model_name)

    def encode(self, texts: List[str]) -> np.ndarray:
        return np.array(self.model.encode(texts, normalize_embeddings=True))

def rank_resumes_against_jd(jd_text: str, resumes_text: List[str]) -> List[Tuple[int, float]]:
    """
    Returns list of (index, score) sorted by score desc.
    """
    embedder = Embedder()
    jd_vec = embedder.encode([jd_text])
    res_vecs = embedder.encode(resumes_text)
    sims = cosine_similarity(res_vecs, jd_vec).reshape(-1)
    ranked = sorted(enumerate(sims), key=lambda x: x[1], reverse=True)
    return ranked
