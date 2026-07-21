import re

SKILLS = {
    "aws", "c++", "ci/cd", "docker", "embeddings", "express", "fastapi",
    "flask", "git", "java", "javascript", "kubernetes", "linux",
    "machine learning", "microservices", "mongodb", "mysql", "nlp",
    "node.js", "numpy", "pandas", "postgresql", "python", "pytorch",
    "react", "redis", "rest api", "scikit-learn", "sql", "system design",
    "tensorflow", "transformers", "websockets",
}


def extract_skills(text: str) -> set[str]:
    normalized = re.sub(r"\s+", " ", text.lower())
    return {skill for skill in SKILLS if re.search(rf"(?<!\w){re.escape(skill)}(?!\w)", normalized)}
