from dotenv import load_dotenv
import os

load_dotenv()

def get_gemini_key():
    return os.getenv("API_KEY")