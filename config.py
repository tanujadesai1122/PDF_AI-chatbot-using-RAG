import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Gemini API configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODEL = "gemini-3.5-flash-lite"
EMBEDDING_MODEL = "gemini-embedding-001"

# Text splitting configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Vector database configuration
TOP_K = 5

def get_gemini_client():
    if not GEMINI_API_KEY:
        raise ValueError("Gemini API key not found in .env file.")

    return genai.Client(api_key=GEMINI_API_KEY)