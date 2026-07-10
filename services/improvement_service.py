import json
from services.ai_service import client, MODEL_NAME

IMPROVEMENT_PROMPT = """
You are a career coach and technical recruiter helping a candidate targeting the role: "{target_role}".

Analyze the resume text below and respond with ONLY a valid JSON object
(no markdown, no code fences, no commentary) in EXACTLY this structure:

{{
  "improved_bullets": [
    {{"original": "string", "improved": "string"}}
  ],
  "skills_gap": {{
    "you_have": ["string"],
    "you_need": ["string"],
    "match_percent": 0
  }},
  "learning_roadmap": [
    {{"stage": "string", "duration": "string", "topics": ["string"], "resources": ["string"]}}
  ]
}}

Rules:
- "improved_bullets": find 4-6 weak or vague bullet points/lines from the resume and rewrite them to be
  stronger, quantified, and achievement-focused. Keep "original" as close as possible to actual resume text.
- "skills_gap": compare the candidate's current skills against what is typically required for "{target_role}".
  "match_percent" is an integer 0-100.
- "learning_roadmap": a 3 to 4 stage learning plan (e.g. Beginner, Intermediate, Advanced, Job-Ready) to
  close the skill gap for "{target_role}". Each stage needs realistic duration, topics, and free/well-known resources.

Resume text:
\"\"\"
{resume_text}
\"\"\"
"""


def generate_improvement_plan(resume_text, target_role):
    """Returns (success, data) with improved_bullets, skills_gap, learning_roadmap."""
    try:
        prompt = IMPROVEMENT_PROMPT.format(target_role=target_role, resume_text=resume_text)
        response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
        cleaned = response.text.strip().replace("```json", "").replace("```", "").strip()
        data = json.loads(cleaned)
        return True, data
    except json.JSONDecodeError:
        return False, "The AI returned an unexpected format. Please try again."
    except Exception as e:
        return False, f"Improvement analysis failed: {str(e)}"