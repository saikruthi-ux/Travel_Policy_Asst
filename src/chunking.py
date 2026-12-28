from typing import Dict, List
from src.config import CHUNK_SIZE, CHUNK_OVERLAP
from src.preprocessing import clean_policy_text


def split_with_overlap(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[str]:
    """Slice text into overlapping character windows for retrieval."""
    cleaned = clean_policy_text(text)
    if not cleaned:
        return []
    segments: List[str] = []
    pos = 0
    step = max(1, size - overlap)
    while pos < len(cleaned):
        segments.append(cleaned[pos : pos + size].strip())
        if pos + size >= len(cleaned):
            break
        pos += step
    return segments


def build_chunks(documents: List[Dict], size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[Dict]:
    """Attach chunk IDs and source metadata to every split segment."""
    output: List[Dict] = []
    for doc in documents:
        parts = split_with_overlap(doc["content"], size=size, overlap=overlap)
        for idx, part in enumerate(parts):
            output.append({
                "id": f"{doc['source']}::c{idx}",
                "text": part,
                "metadata": {**doc["metadata"], "chunk_index": idx},
            })
    return output
