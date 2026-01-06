# ai_support_kb/app_streamlit.py
import streamlit as st
from ingestion import load_documents
from retrieval import retrieve_top_chunks
from llm import call_llm

st.set_page_config(page_title="Company XYZ Customer Support AI", layout="wide")
st.title("🏢 Company XYZ Customer Support AI")
st.write("Enter a customer issue below, and our AI will summarize it, suggest actions, and provide a draft reply you can send to the customer.")

# Load documents once
@st.cache_data
def load_docs():
    return load_documents()

docs = load_docs()

st.header("1️⃣ Enter Customer Issue")
user_issue = st.text_area("Type your issue here:")

num_docs = st.slider("Number of relevant docs to retrieve:", min_value=1, max_value=10, value=3)

if st.button("Analyze") and user_issue:
    with st.spinner("Analyzing tickets and generating AI output..."):
        try:
            top_chunks = retrieve_top_chunks(user_issue, docs, top_k=num_docs)

            st.header("2️⃣ Relevant Context Found")
            for chunk in top_chunks:
                st.markdown(f"**{chunk['filename']} ({chunk['source_type']})**")
                st.markdown(chunk['text'][:500] + "...")
            
            # Build prompt for LLM
            context_text = "\n\n".join([f"{c['filename']}: {c['text']}" for c in top_chunks])
            prompt = f"Customer Issue: {user_issue}\n\nRelevant Context:\n{context_text}\n\nPlease summarize the issue, draft a reply, and suggest next actions."

            llm_result = call_llm(prompt)

            st.header("3️⃣ AI Output (Readable)")
            st.subheader("Issue Summary")
            st.info(llm_result['issue_summary'])
            st.subheader("Draft Reply")
            st.success(llm_result['draft_reply'])
            st.subheader("Recommended Actions")
            for action in llm_result.get("recommended_actions", []):
                st.write(f"• {action}")

            st.header("4️⃣ AI Output (Structured JSON)")
            st.json(llm_result)

        except Exception as e:
            st.error(f"An error occurred: {e}")