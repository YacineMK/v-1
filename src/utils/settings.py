import os


class Config:
    API_KEY = os.environ["API_KEY"]
    GOOGLE_API_KEY = os.environ["GOOGLE_API_KEY"]

    POSTGRES_USER = os.environ["POSTGRES_USER"]
    POSTGRES_PASSWORD = os.environ["POSTGRES_PASSWORD"]
    POSTGRES_DB = os.environ["POSTGRES_DB"]
    POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
    POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", 5432))

    SANDBOXD_URL = os.getenv("SANDBOXD_URL", "http://localhost:9090")
    SANDBOXD_TOKEN = os.environ["SANDBOXD_TOKEN"]


config = Config()
