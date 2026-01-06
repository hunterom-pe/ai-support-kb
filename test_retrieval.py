# test_retrieval.py
from ingestion import load_documents
from retrieval import retrieve_top_chunks
from embeddings import embed

# 1️⃣ Load all documents
docs = load_documents()

# 2️⃣ Generate embeddings for each chunk
for doc in docs:
    doc["embedding"] = embed(doc["text"])

# 3️⃣ Define a query
query = "can't reset password"

# 4️⃣ Retrieve top chunks
top_chunks = retrieve_top_chunks(query, docs, top_k=5)

# 5️⃣ Print results
print("Top relevant chunks for query:", query)
for i, chunk in enumerate(top_chunks):
    print(f"\nRank {i+1} | {chunk['filename']} | {chunk['source_type']}")
    print(chunk["text"][:200], "...\n")