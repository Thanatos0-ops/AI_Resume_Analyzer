import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

ROOT_DIR = BASE_DIR.parent

ENV_PATH = ROOT_DIR / ".env"

UPLOAD_DIR = Path(ROOT_DIR / "uploads")

COOKIE_NAME = "resume_user"

DATABASE_URL = "sqlite:///./resume.db"


load_dotenv(ROOT_DIR / ".env")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if __name__ == "__main__":

    print(BASE_DIR)
    print(ROOT_DIR)
    print(ENV_PATH)
    print(UPLOAD_DIR)

    print("KEY exists:" , GOOGLE_API_KEY is not None)