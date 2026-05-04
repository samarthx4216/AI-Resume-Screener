import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def analyze_resume(resume_text: str, job_description: str, api_key: str = None) -> dict:
    key = api_key or os.getenv("GROQ_API_KEY")
    client = Groq(api_key=key)

    prompt = f"""You are a professional resume screener. Analyze the match between the resume and job description below.

Resume:
{resume_text}

Job Description:
{job_description}

Respond ONLY with a valid JSON object, no markdown, no explanation, exactly this structure:
{{
  "score": <integer 0-100>,
  "verdict": "<one of: Strong Match, Good Match, Partial Match, Weak Match>",
  "matched_skills": [<list of matched skills or keywords, max 8 items>],
  "missing_skills": [<list of important missing skills, max 6 items>],
  "strengths": [<list of 3 candidate strengths>],
  "summary": "<2-3 sentence summary of the candidate fit for this role>"
}}"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=800,
    )

    raw = response.choices[0].message.content.strip()
    clean = raw.replace("```json", "").replace("```", "").strip()
    return json.loads(clean)