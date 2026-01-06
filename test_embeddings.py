from ingestion import load_documents
from embeddings import fake_embedding

docs = load_documents()

for doc in docs:
    doc["embedding"] = fake_embed(doc["text"])

# Check the first one
print(docs[0].keys())
print(len(docs[0]["embedding"]))
