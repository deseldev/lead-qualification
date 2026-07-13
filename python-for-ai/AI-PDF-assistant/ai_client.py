import requests
import os
from dotenv import load_dotenv

load_dotenv()


def ask_groq(prompt_text):
    api_key = os.getenv("GROQ_API_KEY")
    print(api_key[:8] if api_key else "NO KEY FOUND")
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    data = {
        "model": "openai/gpt-oss-20b",
        "messages": [{"role": "user", "content": prompt_text}],
    }
    response = requests.post(url, headers=headers, json=data, timeout=30)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


if __name__ == "__main__":
    result = ask_groq("Say hello in one sentence.")
    print(result)
