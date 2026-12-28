from typing import Dict, List
from src.ingestion import load_policy_documents
from src.chunking import build_chunks
from src.embeddings import cosine_similarity_score
from src.config import TOP_K


class PolicyVectorRetriever:
    """Local chunk retriever compatible with SentenceTransformers/FAISS drop-in."""

    def __init__(self):
        self.documents = load_policy_documents()
        self.chunks = build_chunks(self.documents)

    def search_policy(self, query: str, top_k: int = TOP_K) -> List[Dict]:
        ranked: List[Dict] = []
        for chunk in self.chunks:
            score = cosine_similarity_score(query, chunk["text"])
            if score > 0:
                ranked.append({
                    "text": chunk["text"],
                    "source": chunk["metadata"]["source"],
                    "metadata": chunk["metadata"],
                    "score": round(score, 4),
                })
        ranked.sort(key=lambda item: item["score"], reverse=True)
        return ranked[:top_k]
