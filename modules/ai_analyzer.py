
import json
from google import genai
from google.genai import types

from config import GEMINI_API_KEY, GEMINI_MODEL


def get_gemini_client():

    if not GEMINI_API_KEY:
        raise ValueError(
            "Gemini API key is missing. "
            "Please configure your .env file."
        )

    return genai.Client(api_key=GEMINI_API_KEY)


def analyze_resume_with_ai(
    resume_text,
    job_description,
    ats_results
):

    client = get_gemini_client()

    prompt = f"""
You are an experienced professional resume reviewer
and recruitment specialist.

Analyze the following resume against the job description.

RESUME:
{resume_text[:15000]}

JOB DESCRIPTION:
{job_description[:8000]}

ATS ANALYSIS:
{json.dumps(ats_results, ensure_ascii=False)}

Return valid JSON with exactly these keys:

{{
  "candidate_summary": "Short candidate profile",
  "overall_feedback": "Overall resume evaluation",
  "strengths": [
    "Strength 1",
    "Strength 2"
  ],
  "weaknesses": [
    "Weakness 1",
    "Weakness 2"
  ],
  "improvement_suggestions": [
    "Suggestion 1",
    "Suggestion 2"
  ],
  "summary_rewrite": "Improved professional summary",
  "interview_questions": [
    "Question 1",
    "Question 2"
  ],
  "skill_recommendations": [
    "Recommended skill 1"
  ]
}}

Rules:
1. Use only information supported by the resume.
2. Never invent education, experience, projects or skills.
3. Be constructive and professional.
4. Clearly identify missing information.
5. Do not guarantee job selection.
6. Return JSON only.
"""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.3,
            response_mime_type="application/json"
        )
    )

    try:
        return json.loads(response.text)

    except (json.JSONDecodeError, TypeError):
        raise ValueError(
            "AI returned an invalid response. Please try again."
        )
