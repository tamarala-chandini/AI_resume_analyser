import json
from services.ai_service import client, MODEL_NAME

QUESTION_PROMPT = """
You are an experienced technical interviewer.
Generate interview questions for a candidate applying for the role: "{role}".

Respond with ONLY a valid JSON object (no markdown, no commentary) in this exact structure:
{{
  "hr_questions": ["string", "string", "string"],
  "technical_questions": ["string", "string", "string"]
}}

Generate exactly 5 HR questions and 5 technical questions relevant to this role.
"""

EVALUATION_PROMPT = """
You are an expert interview coach evaluating a candidate's answer.

Question: "{question}"
Candidate's Answer: "{answer}"

Respond with ONLY a valid JSON object (no markdown, no commentary) in this exact structure:
{{
  "score": 0,
  "clarity_feedback": "string",
  "relevance_feedback": "string",
  "confidence_feedback": "string",
  "improved_answer_example": "string",
  "overall_feedback": "string"
}}

Rules:
- "score" is an integer from 0 to 10 rating the overall answer quality.
- Be constructive and specific, not generic.
- "improved_answer_example" should be a short model answer showing how the candidate could have answered better.
"""


def generate_questions(role):
    """Returns (success, data) where data is {'hr_questions': [...], 'technical_questions': [...]}"""
    try:
        prompt = QUESTION_PROMPT.format(role=role)
        response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
        cleaned = response.text.strip().replace("```json", "").replace("```", "").strip()
        data = json.loads(cleaned)
        return True, data
    except json.JSONDecodeError:
        return False, "The AI returned an unexpected format. Please try again."
    except Exception as e:
        return False, f"Question generation failed: {str(e)}"


def evaluate_answer(question, answer):
    """Returns (success, data) where data contains score and feedback fields."""
    try:
        prompt = EVALUATION_PROMPT.format(question=question, answer=answer)
        response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
        cleaned = response.text.strip().replace("```json", "").replace("```", "").strip()
        data = json.loads(cleaned)
        return True, data
    except json.JSONDecodeError:
        return False, "The AI returned an unexpected format. Please try again."
    except Exception as e:
        return False, f"Answer evaluation failed: {str(e)}"