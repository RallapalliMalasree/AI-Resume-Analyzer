import numpy as np

from app.embeddings import get_embedder
from app.schemas import MatchResponse
from app.skills import extract_skills


def analyze_match(resume: str, job: str) -> MatchResponse:
    vectors = get_embedder().encode([resume, job])
    score = float(np.clip(np.dot(vectors[0], vectors[1]), 0.0, 1.0))
    resume_skills = extract_skills(resume)
    job_skills = extract_skills(job)
    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)

    if score >= 0.70:
        recommendation = "Strong match. Emphasize the matched skills and relevant outcomes."
    elif score >= 0.40:
        recommendation = "Moderate match. Address the missing skills with evidence or projects."
    else:
        recommendation = "Limited match. Tailor the resume before applying."

    return MatchResponse(
        similarity_score=round(score * 100, 2),
        matched_skills=matched,
        missing_skills=missing,
        recommendation=recommendation,
    )
