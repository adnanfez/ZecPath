from __future__ import annotations

from ats_engine.jd_parser import (
    JDParser,
    extract_education,
    extract_experience,
    extract_role,
    extract_skills,
    normalize_jd_text,
    normalize_skill_name,
)


def test_normalize_jd_text_expands_abbreviations() -> None:
    text = "Looking for AI/ML engineer with JS and Py skills."
    normalized = normalize_jd_text(text)

    assert "artificial intelligence" in normalized
    assert "machine learning" in normalized
    assert "javascript" in normalized
    assert "python" in normalized


def test_normalize_skill_name_maps_synonyms() -> None:
    assert normalize_skill_name("ML") == "Machine Learning"
    assert normalize_skill_name("PyTorch Framework") == "PyTorch"
    assert normalize_skill_name("Amazon Web Services") == "AWS"
    assert normalize_skill_name("K8s") == "Kubernetes"
    assert normalize_skill_name("JS") == "JavaScript"


def test_extract_skills_detects_supported_taxonomy() -> None:
    text = (
        "Required skills: Python, SQL, Docker, K8s, machine learning, "
        "Natural Language Processing, teamwork"
    )
    skills = extract_skills(text)

    assert "Python" in skills
    assert "SQL" in skills
    assert "Docker" in skills
    assert "Kubernetes" in skills
    assert "Machine Learning" in skills
    assert "NLP" in skills
    assert "Teamwork" in skills


def test_extract_role_handles_variation_python_developer() -> None:
    text = "We are hiring a Python Developer to build backend APIs and services."
    assert extract_role(text) == "Backend Engineer"


def test_extract_experience_parses_range_and_minimum() -> None:
    range_text = "Candidates should have 2-4 years of experience."
    min_text = "Minimum 5 years in software development."

    assert extract_experience(range_text) == {"min_years": 2, "max_years": 4}
    assert extract_experience(min_text) == {"min_years": 5, "max_years": None}


def test_extract_education_detects_multiple_degrees() -> None:
    text = "Required: B.Tech or M.Tech in Computer Science. MBA is a plus."
    education = extract_education(text)
    degrees = {item["degree"] for item in education}

    assert "B.Tech" in degrees
    assert "M.Tech" in degrees
    assert "MBA" in degrees
    assert all(item["required"] is True for item in education)


def test_jd_parser_end_to_end() -> None:
    jd = """
    Job Title: Machine Learning Engineer
    Employment Type: Full-Time
    Location: Remote

    Responsibilities:
    - Build ML models for ranking and recommendations.
    - Deploy model inference services using FastAPI.

    Requirements:
    - 3-5 years of experience in Python, ML, PyTorch, SQL.
    - B.Tech or M.Tech in Computer Science.

    Preferred Skills:
    - AWS, Docker, Kubernetes.
    """

    result = JDParser().parse(jd).to_dict()

    assert result["job_title"] == "ML Engineer"
    assert result["experience"] == {"min_years": 3, "max_years": 5}
    assert "Python" in result["required_skills"]
    assert "Machine Learning" in result["required_skills"]
    assert "PyTorch" in result["required_skills"]
    assert "AWS" in result["preferred_skills"]
    assert result["location"] == "Remote"
    assert result["employment_type"] == "Full-Time"
