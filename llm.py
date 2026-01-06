# ai_support_kb/llm.py
import os
import subprocess
import openai

DEMO_MODE = os.environ.get("DEMO_MODE", "1") == "1"
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

def call_llm(prompt: str):
    """
    Returns a summary, draft reply, and recommended actions.
    Uses Ollama locally if available, or OpenAI API if API key is set.
    """
    if DEMO_MODE:
        return {
            "issue_summary": "The customer is experiencing an issue with their account.",
            "draft_reply": "Dear Customer, We apologize for the inconvenience. Please try resetting your password.",
            "recommended_actions": [
                "Reset password using the portal",
                "Check account settings",
                "Contact support if issue persists"
            ]
        }

    # Use OpenAI API if key is set
    if OPENAI_API_KEY:
        openai.api_key = OPENAI_API_KEY
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role":"user","content":prompt}],
            temperature=0.2
        )
        text = response.choices[0].message.content
        # For simplicity, return as a single text; you can parse JSON here if desired
        return {"issue_summary": text, "draft_reply": text, "recommended_actions": [text]}

    # Try Ollama local
    try:
        result = subprocess.run(
            ["ollama", "run", "mistral", "--prompt", prompt],
            capture_output=True,
            text=True,
            check=True
        )
        text = result.stdout.strip()
        return {"issue_summary": text, "draft_reply": text, "recommended_actions": [text]}
    except Exception as e:
        return {"issue_summary": f"Failed to call LLM: {e}",
                "draft_reply": f"Failed to call LLM: {e}",
                "recommended_actions": []}