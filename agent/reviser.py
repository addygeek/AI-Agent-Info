import json
import google.generativeai as genai
from config import GOOGLE_API_KEY, GEMINI_MODEL

genai.configure(api_key=GOOGLE_API_KEY)


def revise_plan(current_schedule: list[dict], feedbacks: list[dict], daily_hours: float, remaining_days: int) -> list[dict]:
    prompt = f"""You are a learning plan revision engine. Revise the remaining schedule based on user feedback.

Current schedule (remaining days only):
{json.dumps(current_schedule, indent=2)}

User feedback:
{json.dumps(feedbacks, indent=2)}

Constraints:
- Daily hours: {daily_hours}
- Remaining days: {remaining_days}

Based on the feedback:
- If a topic was too hard, allocate more time to it
- If a topic was easy, compress it
- If days were missed, redistribute the content
- Maintain prerequisite ordering

Return a revised JSON array of day schedules (same format as input).
Return ONLY valid JSON, no markdown."""

    model = genai.GenerativeModel(GEMINI_MODEL)
    response = model.generate_content(prompt)

    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        if text.endswith("```"):
            text = text[:-3]

    return json.loads(text)
