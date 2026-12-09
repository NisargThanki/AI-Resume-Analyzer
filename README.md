# AI Resume Analyzer 📄 (ATS Semantic Review)

A Streamlit app that reviews a resume the way an Applicant Tracking System (ATS) and a recruiter would. Upload a resume PDF and get a score, section-by-section feedback and rewritten bullet points. Optionally paste a job description to see how well the resume matches it.

## Features

- **ATS score (0–100)** for the resume overall
- **Job description match score (0–100)** when a job description is provided, plus a list of gaps between the resume and the job
- **Section feedback** for Experience, Projects, Skills and Education
- **Weak bullet points rewritten** with strong action verbs and measurable outcomes
- **Missing elements, improvement areas and contradictions** found in the resume
- The prompt tells the model **not to invent experience**, so suggestions stay honest

## How it works

1. Text is extracted from the uploaded PDF with `pdfplumber` and cleaned.
2. The text (and the job description, if given) is inserted into a structured ATS-style prompt.
3. The prompt is sent to `openai/gpt-oss-120b` through Groq's OpenAI-compatible API.
4. The model returns JSON, which is cleaned, parsed and shown in the app.

## Tech stack

- Python
- Streamlit
- OpenAI Python SDK (pointed at the Groq API)
- pdfplumber

## Project structure

```text
├── resume.py      # Streamlit app (UI)
├── analyzer.py    # Calls the LLM for resume-only or resume + job description analysis
├── prompts.py     # ATS prompt templates
├── utils.py       # PDF text extraction, text cleaning, JSON cleanup
├── config.py      # Model name and API client setup
└── requirements.txt
```

## Run it locally

```bash
git clone https://github.com/NisargThanki/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
pip install -r requirements.txt
```

Add your own Groq API key, either as an environment variable `GROQ_API_KEY` or in `.streamlit/secrets.toml` (see `.streamlit/secrets.toml.example`):

```toml
GROQ_API_KEY = "your-groq-api-key-here"
```

Then run:

```bash
streamlit run resume.py
```
