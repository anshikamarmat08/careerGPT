from django.conf import settings
from groq import Groq

client = Groq(api_key=settings.OPENAI_API_KEY)
MODEL_NAME = settings.MODEL_NAME


def generate_interview_questions(resume_text, jd_text):

    prompt = f"""
Generate interview questions for a fresher Python backend developer.

Return:
1. Basic questions
2. Technical questions
3. Behavioral questions

Resume:
\"\"\"{resume_text}\"\"\"

Job Description:
\"\"\"{jd_text}\"\"\"
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You generate interview questions for Python backend freshers."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=500,
        temperature=0.2
    )

    content = response.choices[0].message.content  # FIXED

    return {
        "questions_text": content
    }
