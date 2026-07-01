import requests
import sys
import os

url = "http://localhost:11434/api/generate"


if len(sys.argv) < 2:
    print("Usage: python main.py <filename>")
    sys.exit(1)
filename = sys.argv[1]

if not os.path.exists(filename):
    print(f"Error: file '{filename}' not found.")
    sys.exit(1)

with open(filename, "r") as f:
    text_to_summarize = f.read().strip()

if not text_to_summarize:
    print("Please enter some text to summarize.")
    sys.exit(1)

prompt = (
    "Summarize the following text in 2 to 3 sentences, "
    "without extra commentary or metadata:\n\n"
    f"{text_to_summarize}"
)

data = {
    "model": "llama3.2",
    "prompt": prompt,
    "stream": False,
}

response = requests.post(url, json=data, timeout=60)
response.raise_for_status()
result = response.json()
summary = result.get("response", "")

print(summary.strip())
