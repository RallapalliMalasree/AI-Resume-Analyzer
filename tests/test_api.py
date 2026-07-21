from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_analyze_returns_skills_and_score():
    response = client.post("/analyze", json={
        "resume_text": "Software engineer building Python FastAPI services with PostgreSQL, Redis, Docker, and AWS.",
        "job_description": "Backend engineer needed for Python REST API development using PostgreSQL, Redis, Docker, and Kubernetes.",
    })
    assert response.status_code == 200
    payload = response.json()
    assert 0 <= payload["similarity_score"] <= 100
    assert {"python", "postgresql", "redis", "docker"} <= set(payload["matched_skills"])
    assert "kubernetes" in payload["missing_skills"]


def test_short_input_is_rejected():
    response = client.post("/analyze", json={"resume_text": "short", "job_description": "also short"})
    assert response.status_code == 422
