# test_ingestion.py
from ingestion import load_documents

docs = load_documents()
print(len(docs))
print(docs[0])
