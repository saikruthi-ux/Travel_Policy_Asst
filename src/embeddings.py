import math
import re
from collections import Counter
from typing import List


def tokenize_text(text: str) -> List[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def cosine_similarity_score(query: str, passage: str) -> float:
    """Compute lightweight lexical cosine similarity for local retrieval."""
    q_counts = Counter(tokenize_text(query))
    p_counts = Counter(tokenize_text(passage))
    if not q_counts or not p_counts:
        return 0.0
    shared = set(q_counts) & set(p_counts)
    dot = sum(q_counts[t] * p_counts[t] for t in shared)
    norm_q = math.sqrt(sum(v * v for v in q_counts.values()))
    norm_p = math.sqrt(sum(v * v for v in p_counts.values()))
    return dot / (norm_q * norm_p) if norm_q and norm_p else 0.0
