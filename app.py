from pathlib import Path
from fastapi import FastAPI, Query
from jobfeed.feed import load, search

app = FastAPI(title="Beep Job Feed API")

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "jobs.json"

@app.get("/")
def home():
    return {"message": "Welcome to Beep Job Feed API"}

@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = Query(default=None), fresher_only: bool = True):
    jobs = load(str(DATA_PATH))
    results = search(jobs, city=city, role_contains=q, fresher_only=fresher_only)
    return {"total": len(results), "jobs": results}
