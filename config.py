import os
from openai import OpenAI

MODEL_NAME = "openai/gpt-oss-120b"
# If you hit model access issues on your account, try:
# MODEL_NAME = "llama-3.1-8b-instant"

def get_api_key():
    """
    Priority:
    1) Streamlit secrets
    2) Environment variable GROQ_API_KEY
    """
    try:
        import streamlit as st
        if "GROQ_API_KEY" in st.secrets:
            return st.secrets["GROQ_API_KEY"]
    except Exception:
        pass
    key = os.getenv("GROQ_API_KEY")
    if not key:
        import streamlit as st
        st.error("Groq API key not found. Add GROQ_API_KEY to .streamlit/secrets.toml "
                 "(see secrets.toml.example) or set it as an environment variable.")
        st.stop()
    return key

api_key = get_api_key()

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)
