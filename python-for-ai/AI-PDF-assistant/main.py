import re

from pdf_reader import read_pdf
from ai_client import ask_groq
import argparse
import sys
import requests

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf_path")
    parser.add_argument("--mode", default="summarize")
    parser.add_argument("--question", default=None)
    args = parser.parse_args()

    try:
        text = read_pdf(args.pdf_path)
    except FileNotFoundError:
        print(f"Error: The file '{args.pdf_path}' was not found.")
        sys.exit(1)

    if not text.strip():
        print("Error: NO TEXT  FOUND IN PDF  .IT COULD BE IMAGE)")
        sys.exit(1)
    args = parser.parse_args()

if args.mode == "ask" and not args.question:
    parser.error("--question is required when --mode is 'ask'.")

    if args.mode == "summarize":
        instructions = "Summarize the following text:"
    elif args.mode == "keypoints":
        instructions = "Extract the key points from the following text:"
    elif args.mode == "ask":
        instructions = (
            f"Answer the following question based on the text: {args.question}"
        )
    else:
        print(f"Error: Unknown mode '{args.mode}'.")
        sys.exit(1)

    prompt = f"{instructions}\n\n{text}"
    try:
        summary = ask_groq(prompt)
    except requests.exceptions.RequestException as e:
        print(f"Error: Failed to get a response from the AI service. {e}")
        sys.exit(1)

    def strip_markdown(text):
        return re.sub(r"\*\*(.*?)\*\*", r"\1", text)

    print(strip_markdown(summary))
