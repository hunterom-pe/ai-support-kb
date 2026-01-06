# ai_support_kb/embeddings.py
import os
import subprocess

import numpy as np

DEMO_MODE = os.environ.get("DEMO_MODE", "1") == "1"  # set to "0" if you want real API locally

def embed(text: str):
    """
    Returns an embedding vector for a given text.
    Uses Ollama locally if available, otherwise returns a fake vector.
    """
    if DEMO_MODE:
        # Fake embedding: return fixed-length vector
        return np.random.rand(7).tolist()
    
    try:
        # Example: Ollama embedding call
        result = subprocess.run(
            ["ollama", "run", "mistral", "--embedding", text],
            capture_output=True,
            text=True,
            check=True
        )
        vector = [float(x) for x in result.stdout.strip().split()]
        return vector
    except Exception as e:
        print(f"Failed to get embedding: {e}")
        # fallback
        return np.random.rand(7).tolist()