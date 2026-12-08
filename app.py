
from pathlib import Path

from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(
    title="Job Feed API",
    description="Search fresher-friendly job opportunities.",
    version="1.0.0",
)

DATA_PATH = Path(__file__).parent / "data" / "jobs.json"


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True,
):
    jobs = load(DATA_PATH)

    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only,
    )

    return {
        "count": len(results),
        "jobs": results,
    }
