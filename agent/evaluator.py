import json
import google.generativeai as genai
from config import GOOGLE_API_KEY, GEMINI_MODEL

genai.configure(api_key=GOOGLE_API_KEY)


def evaluate_feasibility(schedule: list[dict], daily_hours: float) -> dict:
    prompt = f"""You are a schedule feasibility evaluator. Analyze this study schedule for potential issues.

Schedule:
{json.dumps(schedule, indent=2)}

Max daily hours: {daily_hours}

Check for:
1. Days exceeding max hours
2. Consecutive hard difficulty days (more than 2 in a row)
3. Missing review days
4. Unrealistic topic coverage in allocated time
5. Overall feasibility score (1-10)

Return JSON:
{{
  "feasibility_score": 8,
  "is_feasible": true,
  "issues": ["issue 1", "issue 2"],
  "suggestions": ["suggestion 1"],
  "overloaded_days": [5, 12]
}}

Return ONLY valid JSON, no markdown."""

    model = genai.GenerativeModel(GEMINI_MODEL)
    response = model.generate_content(prompt)

    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        if text.endswith("```"):
            text = text[:-3]

    return json.loads(text)
