import json
import google.generativeai as genai
from config import GOOGLE_API_KEY, GEMINI_MODEL

genai.configure(api_key=GOOGLE_API_KEY)


def estimate_effort(modules: list[dict], user_level: str = "intermediate") -> list[dict]:
    prompt = f"""You are a learning effort estimator. Given these modules and a user at {user_level} level,
refine the hour estimates and identify prerequisite gaps.

Modules:
{json.dumps(modules, indent=2)}

For each module, return adjusted estimates considering the user's level.
Return a JSON array with the same structure but updated "estimated_hours" and an added "notes" field with any warnings.
Return ONLY valid JSON, no markdown."""

    model = genai.GenerativeModel(GEMINI_MODEL)
    response = model.generate_content(prompt)

    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        if text.endswith("```"):
            text = text[:-3]

    return json.loads(text)
