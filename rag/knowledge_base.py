import json
import os
import numpy as np

_faiss_index = None
_documents = []
_embedder = None


def _get_embedder():
    global _embedder
    if _embedder is None:
        from sentence_transformers import SentenceTransformer
        from config import EMBEDDING_MODEL
        _embedder = SentenceTransformer(EMBEDDING_MODEL)
    return _embedder


def load_knowledge_base():
    global _faiss_index, _documents
    import faiss

    data_path = os.path.join(os.path.dirname(__file__), "..", "data", "courses.json")
    with open(data_path, "r") as f:
        courses = json.load(f)

    _documents = []
    for course in courses:
        topic = course["topic"]
        for module in course["modules"]:
            doc_text = (
                f"Topic: {topic}. Module: {module['name']}. "
                f"Subtopics: {', '.join(module['subtopics'])}. "
                f"Estimated hours: {module['hours']}. Difficulty: {module['difficulty']}. "
                f"Prerequisites: {', '.join(module['prerequisites']) if module['prerequisites'] else 'None'}."
            )
            _documents.append({
                "text": doc_text,
                "topic": topic,
                "module": module["name"],
                "subtopics": module["subtopics"],
                "hours": module["hours"],
                "difficulty": module["difficulty"],
                "prerequisites": module["prerequisites"],
                "resources": course.get("resources", []),
            })

    embedder = _get_embedder()
    texts = [d["text"] for d in _documents]
    embeddings = embedder.encode(texts, convert_to_numpy=True).astype("float32")

    dim = embeddings.shape[1]
    _faiss_index = faiss.IndexFlatL2(dim)
    _faiss_index.add(embeddings)

    return _faiss_index, _documents


def get_index_and_docs():
    global _faiss_index, _documents
    if _faiss_index is None:
        load_knowledge_base()
    return _faiss_index, _documents
