import requests
from config import *

def generate(prompt, temperature, seed):
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": float(temperature),
            "seed": int(seed),
            "num_ctx": NUM_CTX,
            "num_predict": NUM_PREDICT
        }
    }
    response = requests.post(OLLAMA_URL, json=payload, timeout=REQUEST_TIMEOUT_SECONDS)
    response.raise_for_status()
    data = response.json()
    return data.get("response", ""), data
