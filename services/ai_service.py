import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

MODEL_NAME = "gemini-2.5-flash"

ANALYSIS_PROMPT = """
You are an expert technical recruiter and career coach.
Analyze the following resume text and respond with ONLY a valid JSON object
(no markdown, no code fences, no extra commentary) using EXACTLY this structure:

{{
  "professional_summary": "string",
  "strengths": ["string", "string"],
  "weaknesses": ["string", "string"],
  "missing_skills": ["string", "string"],
  "ats_score": 0,
  "improvement_suggestions": ["string", "string"],
  "recommended_projects": ["string", "string"],
  "recommended_certifications": ["string", "string"],
  "recommended_technical_skills": ["string", "string"],
  "hr_interview_questions": ["string", "string"],
  "technical_interview_questions": ["string", "string"]
}}

Rules:
- "ats_score" must be an integer between 0 and 100 representing ATS (Applicant Tracking System) compatibility.
- Every list should contain 3 to 6 items.
- Base everything strictly on the resume content below. Do not invent details not implied by the resume.

Resume text:
\"\"\"
{resume_text}
\"\"\"
"""


def analyze_resume(resume_text):
    """
    Sends resume text to Gemini and returns structured analysis.
    Returns a tuple: (success: bool, data_or_error)
    """
    try:
        prompt = ANALYSIS_PROMPT.format(resume_text=resume_text)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
        )

        raw_text = response.text.strip()

        cleaned = raw_text.replace("```json", "").replace("```", "").strip()

        data = json.loads(cleaned)

        return True, data

    except json.JSONDecodeError:
        return False, "The AI returned an unexpected format. Please try again."

    except Exception as e:
        return False, f"AI analysis failed: {str(e)}"