import json
import google.generativeai as genai
from config import GOOGLE_API_KEY, GEMINI_MODEL
from rag.retriever import retrieve_relevant_modules

genai.configure(api_key=GOOGLE_API_KEY)


def decompose_goal(goal: str, total_days: int, daily_hours: float, difficulty: str = "intermediate") -> dict:
    relevant = retrieve_relevant_modules(goal, top_k=10)

    context = ""
    if relevant:
        context = "Relevant knowledge base modules:\n"
        for r in relevant:
            context += f"- {r['module']} ({r['topic']}): {', '.join(r['subtopics'])} [{r['hours']}h, {r['difficulty']}]\n"

    total_hours = total_days * daily_hours

    prompt = f"""You are a learning plan architect. Decompose the following learning goal into structured modules.

Goal: {goal}
Available time: {total_days} days, {daily_hours} hours/day (total: {total_hours} hours)
Preferred difficulty: {difficulty}

{context}

Return a JSON object with this exact structure:
{{
  "modules": [
    {{
      "name": "Module Name",
      "subtopics": ["Subtopic 1", "Subtopic 2"],
      "estimated_hours": 10,
      "difficulty": "easy|medium|hard",
      "prerequisites": ["Other Module Name"],
      "order": 1,
      "resources": ["Resource 1"]
    }}
  ],
  "milestones": [
    {{"after_module": "Module Name", "description": "Milestone description"}}
  ],
  "total_estimated_hours": 80
}}

Ensure total estimated hours fits within {total_hours} hours. Order modules by prerequisites.
Return ONLY valid JSON, no markdown formatting."""

    model = genai.GenerativeModel(GEMINI_MODEL)
    response = model.generate_content(prompt)

    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        if text.endswith("```"):
            text = text[:-3]

    return json.loads(text)
