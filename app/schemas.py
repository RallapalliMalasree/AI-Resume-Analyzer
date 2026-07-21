from pydantic import BaseModel, Field


class MatchRequest(BaseModel):
    resume_text: str = Field(min_length=20)
    job_description: str = Field(min_length=20)


class MatchResponse(BaseModel):
    similarity_score: float
    matched_skills: list[str]
    missing_skills: list[str]
    recommendation: str
