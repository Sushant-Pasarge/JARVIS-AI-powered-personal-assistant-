# core/groq_module.py

import requests
from config.settings import GROQ_API_KEY

def get_groq_response(prompt):
    try:
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "llama3-8b-8192",  # Or llama3-8b-8192
            "messages": [{"role": "user", "content": prompt}]
        }

        response = requests.post("https://api.groq.com/openai/v1/chat/completions", json=data, headers=headers)

        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"].strip()
        else:
            return f"Groq API Error: {response.status_code} - {response.text}"
    except Exception:
        return "There was an issue getting a response from Groq."