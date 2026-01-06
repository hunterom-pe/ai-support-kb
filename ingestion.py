import os
from chunking import chunk_text

def load_documents(base_path="docs"):
    documents = []

    for root, _, files in os.walk(base_path):
        for file in files:
            if not file.endswith(".md"):
                continue

            filepath = os.path.join(root, file)

            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()

            if "customer_support" in root:
                source_type = "customer_support"
            elif "internal_sops" in root:
                source_type = "internal_sop"
            else:
                source_type = "unknown"

            chunks = chunk_text(text)

            for i, chunk in enumerate(chunks):
                documents.append({
                    "text": chunk,
                    "source_type": source_type,
                    "filename": file,
                    "chunk_id": i
                })

    return documents