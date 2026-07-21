# AI Resume Analyzer

FastAPI service that compares a resume with a job description, calculates an embedding-based similarity score, and identifies matched and missing technical skills.

## Features

- `POST /analyze` matching API
- Semantic embeddings through Sentence Transformers when installed
- Deterministic local embedding fallback for offline development
- Skill matching and gap analysis
- Pydantic validation and OpenAPI documentation
- Automated tests, Docker support, and GitHub Actions CI

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
uvicorn app.main:app --reload
```

Open `http://localhost:8000/docs` for the interactive API documentation.

For transformer embeddings, install the optional dependency:

```bash
pip install -e '.[ml]'
```

## Example

```bash
curl -X POST http://localhost:8000/analyze \
  -H 'Content-Type: application/json' \
  --data @sample_data/request.json
```

The response contains a percentage similarity score, matched skills, missing skills, and a recommendation for tailoring the resume.

## Test

```bash
pytest -q
```

## Architecture

1. Validate resume and job-description text.
2. Generate normalized document embeddings.
3. Calculate cosine similarity.
4. Extract skills from both documents.
5. Return matched skills, gaps, and an application recommendation.

## Author

Malasree Rallapalli
