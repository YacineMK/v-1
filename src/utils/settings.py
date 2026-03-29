from dotenv import load_dotenv
import os
from pathlib import Path

load_dotenv()

class Config:
    # API Keys
    ANTHROPIC_API_KEY = os.getenv("CLAUDE_API_KEY")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    SGAI_API_KEY = os.getenv("SGAI_API_KEY")
    
    # PostgreSQL Configuration
    POSTGRES_USER = os.getenv("POSTGRES_USER")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
    POSTGRES_DB = os.getenv("POSTGRES_DB")
    POSTGRES_HOST = os.getenv("POSTGRES_HOST")
    POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", 5432))
    
    # Redis Configuration
    REDIS_HOST = os.getenv("REDIS_HOST")
    REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
    REDIS_DB = int(os.getenv("REDIS_DB", 0))
    
    # Project Configuration
    REPO_URL = os.getenv("REPO_URL")
    WORKSPACE_ROOT = Path(os.getenv("WORKSPACE_ROOT", "/home/soyed/Documents/workspaces/app"))
    PROJECT_DIR = Path(os.getenv("PROJECT_DIR") or os.getenv("WORKSPACE_ROOT", "/home/soyed/Documents/workspaces/app"))

config = Config()