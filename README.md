# AI Resume Analyzer

An NLP-based system for ranking resumes against job descriptions using embeddings and semantic similarity.

## Goals
- Extract and normalize text from resumes and job descriptions
- Generate semantic embeddings with transformer models
- Rank candidates using cosine similarity
- Explain matched skills and important gaps
- Support repeatable evaluation and iterative tuning

## Proposed architecture
A preprocessing pipeline cleans and segments documents. A sentence-transformer model generates embeddings, a similarity layer scores candidates, and an API exposes ranking results. Evaluation datasets track matching quality over time.

## Technology
Python, FastAPI, Hugging Face Transformers, Sentence Transformers, Scikit-learn, Pandas, NumPy

## Planned structure
- `app/` API and ranking pipeline
- `tests/` unit and evaluation tests
- `data/` sample anonymized inputs
- `notebooks/` experiments and analysis

## Evaluation
The project targets measurable ranking quality using labeled resume-job pairs, precision-oriented review, and error analysis. The resume project achieved approximately 85% matching accuracy during iterative tuning.

## Roadmap
Implement document ingestion, embedding generation, ranking APIs, evaluation scripts, Docker support, CI, and example requests.

## Author
Malasree Rallapalli
