import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)


def call_groq(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    return response.choices[0].message.content


def build_prompt(lead):
    prompt = f"""You are a lead qualification assistant. Analyze the lead below and score it.

Lead info:
Company: {lead["Company"]}
Contact: {lead["Contact Name"]}, {lead["Title"]}
Notes: {lead["Notes"]}

Score the lead on these 4 signals, each from 0-10:
- need: how clearly they describe a problem to solve
- timeline: urgency/deadline signals
- budget: any mention of budget or ability to pay
- authority: whether this person sounds like a decision-maker

Then give an overall_score (0-100) and a verdict of "Hot", "Warm", or "Cold".

Respond with ONLY valid JSON in this exact format, no other text:
{{"need_score": 0, "timeline_score": 0, "budget_score": 0, "authority_score": 0, "overall_score": 0, "verdict": "", "reasoning": ""}}
"""
    return prompt


def score_lead(lead):
    prompt = build_prompt(lead)
    raw_response = call_groq(prompt)
    scored = json.loads(raw_response)
    return scored


if __name__ == "__main__":
    from main import read_csv

    leads = read_csv("leads.csv")
    result = score_lead(leads[0])
    print(result)
