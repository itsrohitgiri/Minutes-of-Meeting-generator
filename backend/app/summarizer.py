import os
import json
from groq import Groq
from . import schemas
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_mom(transcript: str) -> schemas.MoMResponse:
    """
    Generate structured Minutes of Meeting (MoM) from transcript using GPT.
    Returns ONLY JSON strictly about the meeting transcript.
    """
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("GROQ_API_KEY is not set in environment variables.")

    # Strict prompt
    prompt = f"""
You are a strict JSON generator. Only analyze the meeting transcript below and generate the Minutes of Meeting.
Do NOT add examples, explanations, or code. Return ONLY valid JSON.

Meeting Transcript:
\"\"\"{transcript}\"\"\"

Generate structured Minutes of Meeting with these keys:
- summary: short overview of the discussion
- decisions: list of decisions made during the meeting
- action_items: list of objects with "item", "responsible", and optional "deadline"
- open_questions: list of any open questions

Respond ONLY in JSON format:

{{
  "summary": "...",
  "decisions": ["..."],
  "action_items": [{{"item": "...", "responsible": "...", "deadline": "..."}}],
  "open_questions": ["..."]
}}
"""

    try:
        # Call GPT
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,  # deterministic
        )

        content = response.choices[0].message.content.strip()

        # Parse JSON strictly
        try:
            data = json.loads(content)
        except json.JSONDecodeError:
            print("⚠️ JSON parse failed, raw model output:", content)
            data = {
                "summary": content,
                "decisions": [],
                "action_items": [],
                "open_questions": []
            }

        # Ensure all keys exist
        summary = data.get("summary", "")
        decisions = data.get("decisions", [])
        action_items = data.get("action_items", [])
        open_questions = data.get("open_questions", [])

        return schemas.MoMResponse(
            summary=summary,
            decisions=decisions,
            action_items=action_items,
            open_questions=open_questions
        )

    except Exception as e:
        raise RuntimeError(f"Summarization failed: {str(e)}")
