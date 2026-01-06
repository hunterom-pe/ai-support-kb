# 🏢 Company XYZ Customer Support AI

A Python-based Streamlit app that helps customer support teams quickly summarize user issues, suggest next actions, and draft replies using AI. Ideal for Enterprise customer support workflows.

**Quickly turn customer issues into actionable insights.**  
Enter an issue, and this AI-powered Streamlit app will summarize it, suggest next actions, and generate a draft reply—helping support teams save time and respond faster.

---

## Features

- Enter a customer issue or select from sample issues
- Retrieve relevant documentation and tickets for context
- Generate AI-driven summaries, draft replies, and recommended actions
- Output is presented both as:
  - **Readable text** for immediate use
  - **Structured JSON** for integration with other systems
- User-friendly interface with color-coded sections
- Fully offline compatible with fake embeddings or connected to a real LLM (Ollama or OpenAI)
- Easily extendable knowledge base for enterprise documentation

---

## How to Use

1. Clone this repository:

bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO

2.	Create a virtual environment:

python3 -m venv venv
source venv/bin/activate

3.	Install dependencies:

pip install -r requirements.txt

4.	Run the app:

streamlit run ai_support_kb/app_streamlit.py

5.	Enter a customer issue and click Analyze to generate summaries, draft replies, and recommended actions.

Extending the App

	•	Add new markdown documents in the docs/ folder to expand the knowledge base
	•	Replace fake embeddings with real embeddings from Ollama or OpenAI
	•	Integrate other LLMs for more advanced summarization
	•	Customize the Streamlit UI with additional sections or features

⸻
