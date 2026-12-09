from config import client, MODEL_NAME
from prompts import PROMPT_TEMPLATE, get_jd_prompt

def analyze_resume(resume_text):
    prompt = PROMPT_TEMPLATE.format(resume_text=resume_text)

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You evaluate resumes like a recruiter-facing ATS assistant. "
                    "Return only valid JSON."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.2,
        max_tokens=1400,
    )

    return response.choices[0].message.content

def analyze_resume_with_jd(resume_text, jd_text):
    prompt = get_jd_prompt(resume_text, jd_text)

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You evaluate resumes like a recruiter-facing ATS assistant. "
                    "Return only valid JSON."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.2,
        max_tokens=1600,
    )

    return response.choices[0].message.content
