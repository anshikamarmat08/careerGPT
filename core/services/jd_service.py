from django.conf import settings
from groq import Groq
import json
import re

client = Groq(api_key=settings.OPENAI_API_KEY)
MODEL_NAME = settings.MODEL_NAME


def jd_analyze(text: str):
    prompt = f"""
Extract required_skills, preferred_skills, responsibilities, ats_keywords.

Return STRICT JSON ONLY:
{{
  "required_skills": [...],
  "preferred_skills": [...],
  "responsibilities": [...],
  "ats_keywords": [...]
}}

JD:
\"\"\"{text}\"\"\"
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You extract structured information from job descriptions."},
            {"role": "user", "content": prompt}
        ],
        temperature=0,
        max_tokens=500
    )

    raw_output = response.choices[0].message.content  # FIXED

    try:
        json_str = re.search(r"\{.*\}", raw_output, re.S).group()
        data = json.loads(json_str)
    except:
        data = {
            "required_skills": ["Python"],
            "preferred_skills": [],
            "responsibilities": [],
            "ats_keywords": []
        }

    return {
        "original_text": text,
        "required_skills": data.get("required_skills", []),
        "preferred_skills": data.get("preferred_skills", []),
        "responsibilities": data.get("responsibilities", []),
        "ats_keywords": data.get("ats_keywords", [])
    }
