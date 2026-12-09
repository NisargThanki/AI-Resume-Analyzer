import re
import json
import pdfplumber

def extract_text_from_pdf(uploaded_file):
    text = ""
    try:
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        raise RuntimeError(f"Failed to read PDF: {e}")
    return text.strip()

def preprocess_text(text):
    text = re.sub(r"\r", "\n", text)
    text = re.sub(r"\n{2,}", "\n", text)
    text = re.sub(r"[•●▪◦*]", "-", text)
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()

def clean_model_output_to_json(raw_text):
    """
    Handles:
    - markdown code fences
    - stray leading/trailing text
    """
    if not raw_text:
        raise ValueError("Empty model response.")

    text = raw_text.strip()

    # Remove ```json ... ``` or ``` ... ```
    text = re.sub(r"^```json\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^```\s*", "", text)
    text = re.sub(r"\s*```$", "", text)

    # Try direct parse first
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Fallback: extract the first JSON object block
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1 and end > start:
        candidate = text[start:end+1]
        return json.loads(candidate)

    raise ValueError("Could not parse JSON from model response.")
