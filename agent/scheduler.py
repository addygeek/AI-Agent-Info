import json
import google.generativeai as genai
from config import GOOGLE_API_KEY, GEMINI_MODEL

genai.configure(api_key=GOOGLE_API_KEY)


def generate_schedule(modules: list[dict], total_days: int, daily_hours: float) -> list[dict]:
    prompt = f"""You are a study schedule planner. Create a day-wise study schedule.

Modules (in order):
{json.dumps(modules, indent=2)}

Constraints:
- Total days: {total_days}
- Daily study hours: {daily_hours}
- Respect module ordering and prerequisites
- Spread difficulty evenly — don't overload any single day
- Include review/practice days periodically

Return a JSON array of day schedules:
[
  {{
    "day": 1,
    "topic": "Module Name",
    "subtopics": "Specific subtopics for this day",
    "hours": 3.0,
    "difficulty": "easy|medium|hard",
    "activity_type": "learning|practice|review|project"
  }}
]

Cover all {total_days} days. Return ONLY valid JSON, no markdown."""

    model = genai.GenerativeModel(GEMINI_MODEL)
    response = model.generate_content(prompt)

    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        if text.endswith("```"):
            text = text[:-3]

    return json.loads(text)
