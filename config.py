
import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Read API key from Streamlit Cloud Secrets
if not GEMINI_API_KEY:
    try:
        GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        GEMINI_API_KEY = None

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.8-flash"
)

APP_NAME = "AI Resume Analyzer"
APP_VERSION = "1.0.0"

MAX_FILE_SIZE_MB = 10

ALLOWED_EXTENSIONS = [
    "pdf", "docx", "jpg", "jpeg", "png", "webp"
]
