# ai_support_kb/retrieval.py
from embeddings import embed
import numpy as np

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
        return 0
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def retrieve_top_chunks(query, docs, top_k=3):
    query_embedding = embed(query)
    scored = []
    for doc in docs:
        doc_emb = doc.get("embedding") or embed(doc["text"])
        score = cosine_similarity(query_embedding, doc_emb)
        scored.append((score, doc))
    scored.sort(reverse=True, key=lambda x: x[0])
    top_chunks = [d for _, d in scored[:top_k]]
    return top_chunks