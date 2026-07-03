from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"

RESUME_DIR = DATA_DIR / "resumes"

JOB_DESCRIPTION_DIR = DATA_DIR / "job_descriptions"

CHROMA_DB_DIR = PROJECT_ROOT / "chroma_db"

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "all-MiniLM-L6-v2",
)

CHROMA_COLLECTION = os.getenv(
    "CHROMA_COLLECTION",
    "resumes",
)