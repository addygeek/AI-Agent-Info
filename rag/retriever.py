import numpy as np
from rag.knowledge_base import get_index_and_docs, _get_embedder


def retrieve_relevant_modules(query: str, top_k: int = 10) -> list[dict]:
    index, documents = get_index_and_docs()
    embedder = _get_embedder()

    query_vec = embedder.encode([query], convert_to_numpy=True).astype("float32")
    distances, indices = index.search(query_vec, min(top_k, len(documents)))

    results = []
    for i, idx in enumerate(indices[0]):
        if idx < len(documents):
            doc = documents[idx].copy()
            doc["score"] = float(distances[0][i])
            results.append(doc)
    return results
