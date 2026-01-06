from ingestion import load_documents
from embeddings import fake_embedding
from retrieval import retrieve_top_chunks
from llm import call_llm

# Load docs
docs = load_documents()
for doc in docs:
    doc["embedding"] = fake_embedding(doc["text"])

# Example user query
query = "iOS app crashes on login"

# Retrieve top chunks
top_chunks = retrieve_top_chunks(query, docs)

# Build context for LLM
context_text = "\n\n".join([chunk["text"] for chunk in top_chunks])
prompt = f"Answer the following customer support query using the context below:\n\nContext:\n{context_text}\n\nQuery: {query}\n\nResponse:"

# Call the LLM
response = call_llm(prompt)
print("LLM Output:")
print(response)
