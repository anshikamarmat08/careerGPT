from django.conf import settings
from groq import Groq
import re
import json

client = Groq(api_key=settings.OPENAI_API_KEY)
MODEL_NAME = settings.MODEL_NAME

SYNONYMS = {
    "postgres": "PostgreSQL",
    "postgresql": "PostgreSQL",
    "sql": "SQL",
    "rest": "REST",
    "rest api": "REST",
    "django rest framework": "Django REST Framework",
    "django": "Django",
    "mysql": "MySQL",
    "mongodb": "MongoDB",
    "git": "Git",
    "python": "Python"
}

def normalize_skill(s: str) -> str:
    return SYNONYMS.get(s.strip().lower(), s.strip())


def extract_skills_from_text(text):
    found = []
    text_lower = text.lower()
    for key, proper in SYNONYMS.items():
        if key in text_lower:
            found.append({"skill": proper, "confidence": 0.8})
    return found


def resume_rewrite(text: str):

    prompt = f"""
Rewrite this resume/project description into 3 short, crisp, fresher-friendly bullet points
for a Python backend role. Then extract important technical skills.

Return EXACTLY the format:

BULLETS:
- ...
- ...
- ...

SKILLS_JSON: ["Python","Django","SQL"]

Text:
\"\"\"{text}\"\"\"
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You rewrite resumes professionally for freshers."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=400,
        temperature=0.2
    )

    raw_output = response.choices[0].message.content  # FIXED

    bullets = raw_output.split("SKILLS_JSON:")[0].strip()

    skills = []
    try:
        match = re.search(r"SKILLS_JSON:\s*(\[[^\]]*\])", raw_output)
        if match:
            parsed = json.loads(match.group(1))
            skills = [{"skill": normalize_skill(s), "confidence": 0.9} for s in parsed]
        else:
            skills = extract_skills_from_text(text)
    except:
        skills = extract_skills_from_text(text)

    return {
        "original_text": text,
        "rewritten_text": bullets,
        "extracted_skills": skills,
        "suggestions": []
    }
