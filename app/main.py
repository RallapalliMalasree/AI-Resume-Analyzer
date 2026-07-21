from fastapi import FastAPI

from app.schemas import MatchRequest, MatchResponse
from app.service import analyze_match

app = FastAPI(title="AI Resume Analyzer", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/analyze", response_model=MatchResponse)
def analyze(request: MatchRequest) -> MatchResponse:
    return analyze_match(request.resume_text, request.job_description)
