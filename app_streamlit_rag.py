import streamlit as st
from ingestion import load_documents
from embeddings import fake_embedding
from retrieval import retrieve_top_chunks
from llm import call_llm

st.set_page_config(page_title="Enterprise Support AI", page_icon="🤖")

st.title("🤖 Enterprise AI Support Demo")

# Load and embed docs (cached for performance)
@st.cache_data
def load_and_embed_docs():
    docs = load_documents()
    for doc in docs:
        doc["embedding"] = fake_embedding(doc["text"])
    return docs

docs = load_and_embed_docs()

# User input
query = st.text_area("Enter Customer Issue", height=100)

if st.button("Analyze"):
    if not query.strip():
        st.warning("Please enter a customer issue!")
    else:
        # Retrieve top chunks
        top_chunks = retrieve_top_chunks(query, docs, top_k=5)

        # Show relevant context
        st.subheader("🔍 Relevant Context Found")
        for chunk in top_chunks:
            st.markdown(f"- {chunk['filename']}: {chunk['text'][:150]}...")

        # Build prompt
        context_text = "\n\n".join([chunk["text"] for chunk in top_chunks])
        prompt = f"Answer the following customer support query using the context below:\n\nContext:\n{context_text}\n\nQuery: {query}\n\nResponse:"

        # Call LLM
        st.subheader("💡 AI Output")
        response = call_llm(prompt)
        st.text_area("AI Response", response, height=200)
