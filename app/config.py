import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def get_groq_client():
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not found in environment variables.")
    
    return Groq(api_key=GROQ_API_KEY)

# ✅ Optional: base paths used across the project
UPLOAD_DIR = "app/data/uploads"
CHUNKS_JSON_PATH = "app/data/chunks_output.json"