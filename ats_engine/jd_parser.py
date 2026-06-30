from __future__ import annotations

import re
import unicodedata
from dataclasses import asdict, dataclass
from typing import Any

from utils.logger import get_logger


ABBREVIATION_MAP: dict[str, str] = {
    "ml": "machine learning",
    "ai": "artificial intelligence",
    "js": "javascript",
    "py": "python",
}

SKILL_SYNONYMS: dict[str, str] = {
    "python": "Python",
    "py": "Python",
    "java": "Java",
    "c++": "C++",
    "cpp": "C++",
    "javascript": "JavaScript",
    "js": "JavaScript",
    "typescript": "TypeScript",
    "ts": "TypeScript",
    "go": "Go",
    "golang": "Go",
    "rust": "Rust",
    "machine learning": "Machine Learning",
    "ml": "Machine Learning",
    "deep learning": "Deep Learning",
    "nlp": "NLP",
    "natural language processing": "NLP",
    "computer vision": "Computer Vision",
    "cv": "Computer Vision",
    "pytorch": "PyTorch",
    "pytorch framework": "PyTorch",
    "tensorflow": "TensorFlow",
    "scikit-learn": "Scikit-Learn",
    "sklearn": "Scikit-Learn",
    "sql": "SQL",
    "postgresql": "PostgreSQL",
    "postgres": "PostgreSQL",
    "mysql": "MySQL",
    "mongodb": "MongoDB",
    "spark": "Spark",
    "apache spark": "Spark",
    "hadoop": "Hadoop",
    "aws": "AWS",
    "amazon web services": "AWS",
    "azure": "Azure",
    "gcp": "GCP",
    "google cloud": "GCP",
    "google cloud platform": "GCP",
    "docker": "Docker",
    "kubernetes": "Kubernetes",
    "k8s": "Kubernetes",
    "jenkins": "Jenkins",
    "github actions": "GitHub Actions",
    "react": "React",
    "angular": "Angular",
    "node.js": "Node.js",
    "nodejs": "Node.js",
    "node": "Node.js",
    "fastapi": "FastAPI",
    "django": "Django",
    "flask": "Flask",
    "communication": "Communication",
    "leadership": "Leadership",
    "teamwork": "Teamwork",
    "problem solving": "Problem Solving",
    "problem-solving": "Problem Solving",
    "artificial intelligence": "AI",
    "ai": "AI",
}

SUPPORTED_SKILLS: set[str] = {
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "TypeScript",
    "Go",
    "Rust",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "Computer Vision",
    "PyTorch",
    "TensorFlow",
    "Scikit-Learn",
    "SQL",
    "PostgreSQL",
    "MySQL",
    "MongoDB",
    "Spark",
    "Hadoop",
    "AWS",
    "Azure",
    "GCP",
    "Docker",
    "Kubernetes",
    "Jenkins",
    "GitHub Actions",
    "React",
    "Angular",
    "Node.js",
    "FastAPI",
    "Django",
    "Flask",
    "Communication",
    "Leadership",
    "Teamwork",
    "Problem Solving",
    "AI",
}

ROLE_PATTERNS: list[tuple[str, list[str]]] = [
    ("Software Engineer", [r"software engineer", r"software developer"]),
    ("Backend Engineer", [r"backend engineer", r"backend developer", r"python developer"]),
    ("Frontend Engineer", [r"frontend engineer", r"front end engineer", r"frontend developer"]),
    ("Full Stack Developer", [r"full stack developer", r"full-stack developer"]),
    ("Data Scientist", [r"data scientist"]),
    ("ML Engineer", [r"ml engineer", r"machine learning engineer"]),
    ("AI Engineer", [r"ai engineer", r"artificial intelligence engineer"]),
    ("DevOps Engineer", [r"devops engineer", r"site reliability engineer", r"sre"]),
    ("Cloud Engineer", [r"cloud engineer", r"cloud architect"]),
    ("HR Executive", [r"hr executive", r"human resources executive", r"hr specialist"]),
    ("Marketing Manager", [r"marketing manager", r"growth marketing manager"]),
    ("Sales Executive", [r"sales executive", r"business development executive"]),
]

DEGREE_PATTERNS: dict[str, str] = {
    r"b\.?tech": "B.Tech",
    r"b\.?e\.?": "B.E.",
    r"b\.?sc": "B.Sc",
    r"m\.?tech": "M.Tech",
    r"mca": "MCA",
    r"mba": "MBA",
    r"ph\.?d": "PhD",
}

EMPLOYMENT_TYPES: dict[str, str] = {
    "full-time": "Full-Time",
    "full time": "Full-Time",
    "part-time": "Part-Time",
    "part time": "Part-Time",
    "contract": "Contract",
    "internship": "Internship",
    "freelance": "Freelance",
}

SENIORITY_PATTERNS: list[tuple[str, str]] = [
    ("Intern", r"\bintern\b"),
    ("Entry-Level", r"\b(entry level|entry-level|junior|fresher)\b"),
    ("Mid-Level", r"\b(mid level|mid-level|2-5 years|3-6 years)\b"),
    ("Senior", r"\b(senior|sr\.|lead|principal|staff)\b"),
]

_SECTION_HINTS = {
    "required": ("must", "required", "mandatory", "minimum qualifications"),
    "preferred": ("preferred", "good to have", "nice to have", "plus"),
}


@dataclass(frozen=True)
class ExperienceRequirement:
    min_years: int | None
    max_years: int | None


@dataclass(frozen=True)
class EducationRequirement:
    degree: str
    required: bool


@dataclass(frozen=True)
class JobRequirement:
    job_title: str
    required_skills: list[str]
    preferred_skills: list[str]
    experience: dict[str, int | None]
    education: list[str]
    certifications: list[str]
    responsibilities: list[str]
    location: str | None
    employment_type: str | None
    seniority: str | None

    def to_dict(self) -> dict[str, Any]:
        """Convert job requirement object to dictionary.

        Returns:
            Dictionary with JSON-serializable parser output.
        """
        return asdict(self)


def normalize_jd_text(text: str) -> str:
    """Normalize raw JD text into a parser-friendly representation.

    Args:
        text: Raw JD text.

    Returns:
        Normalized text with lowercase, cleaned punctuation, and abbreviations expanded.
    """
    if not text:
        return ""

    normalized = unicodedata.normalize("NFKC", text)
    normalized = normalized.replace("\r\n", "\n").replace("\r", "\n")
    normalized = normalized.lower()

    for source, target in ABBREVIATION_MAP.items():
        normalized = re.sub(rf"\b{re.escape(source)}\b", target, normalized)

    normalized = normalized.replace("&", " and ")
    normalized = re.sub(r"[“”]", '"', normalized)
    normalized = re.sub(r"[’]", "'", normalized)

    normalized = re.sub(r"[^a-z0-9\n.,:+\-/#() ]", " ", normalized)
    normalized = re.sub(r"[ \t]+", " ", normalized)
    normalized = re.sub(r"\n{3,}", "\n\n", normalized)

    processed_lines: list[str] = []
    for line in normalized.split("\n"):
        line = line.strip()
        if not line:
            continue

        # Normalize delimiter spacing while preserving line structure.
        line = re.sub(r"\s*([,:;])\s*", r"\1 ", line)
        line = re.sub(r"\s{2,}", " ", line)
        processed_lines.append(line.strip())

    return "\n".join(processed_lines)


def normalize_skill_name(skill_name: str) -> str:
    """Normalize a skill synonym to a canonical skill label.

    Args:
        skill_name: Raw skill phrase.

    Returns:
        Canonical skill name if found, otherwise title-cased original.
    """
    key = skill_name.strip().lower()
    return SKILL_SYNONYMS.get(key, skill_name.strip().title())


def extract_skills(text: str) -> list[str]:
    """Extract unique skills from text using synonym and vocabulary matching.

    Args:
        text: Raw or normalized JD text.

    Returns:
        Canonical list of skills sorted alphabetically.
    """
    haystack = normalize_jd_text(text)
    found: set[str] = set()

    for raw_name in SKILL_SYNONYMS:
        pattern = rf"\b{re.escape(raw_name)}\b"
        if re.search(pattern, haystack):
            canonical = normalize_skill_name(raw_name)
            if canonical in SUPPORTED_SKILLS:
                found.add(canonical)

    return sorted(found)


def extract_role(text: str) -> str:
    """Extract a role name from job description text.

    Args:
        text: JD text.

    Returns:
        Best-matched canonical role, or "Unknown Role".
    """
    haystack = normalize_jd_text(text)

    title_match = re.search(r"(?:job title|role)\s*:\s*([^\n]+)", haystack)
    if title_match:
        candidate_title = title_match.group(1).strip()
        for canonical, variants in ROLE_PATTERNS:
            if any(re.search(rf"\b{variant}\b", candidate_title) for variant in variants):
                return canonical

    for canonical, variants in ROLE_PATTERNS:
        if any(re.search(rf"\b{variant}\b", haystack) for variant in variants):
            return canonical

    return "Unknown Role"


def extract_experience(text: str) -> dict[str, int | None]:
    """Extract experience range from JD text.

    Args:
        text: JD text.

    Returns:
        Experience object with min_years and max_years.
    """
    haystack = normalize_jd_text(text)

    range_match = re.search(r"\b(\d{1,2})\s*[-to]{1,3}\s*(\d{1,2})\s*\+?\s*years?\b", haystack)
    if range_match:
        min_years = int(range_match.group(1))
        max_years = int(range_match.group(2))
        if min_years > max_years:
            min_years, max_years = max_years, min_years
        return {"min_years": min_years, "max_years": max_years}

    min_match = re.search(r"(?:minimum|min|at least)\s*(\d{1,2})\s*\+?\s*years?", haystack)
    if min_match:
        return {"min_years": int(min_match.group(1)), "max_years": None}

    plus_match = re.search(r"\b(\d{1,2})\s*\+\s*years?\b", haystack)
    if plus_match:
        return {"min_years": int(plus_match.group(1)), "max_years": None}

    plain_match = re.search(r"\b(\d{1,2})\s*years?\b", haystack)
    if plain_match:
        years = int(plain_match.group(1))
        return {"min_years": years, "max_years": years}

    return {"min_years": None, "max_years": None}


def extract_education(text: str) -> list[dict[str, str | bool]]:
    """Extract degree requirements from JD text.

    Args:
        text: JD text.

    Returns:
        List of extracted degree objects.
    """
    haystack = normalize_jd_text(text)
    is_required = bool(re.search(r"\b(required|must have|mandatory|min(imum)?)\b", haystack))

    found: list[dict[str, str | bool]] = []
    seen: set[str] = set()

    for pattern, degree in DEGREE_PATTERNS.items():
        if re.search(rf"\b{pattern}\b", haystack):
            if degree not in seen:
                found.append({"degree": degree, "required": is_required})
                seen.add(degree)

    return found


def _split_required_preferred_skills(text: str) -> tuple[list[str], list[str]]:
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    required: set[str] = set()
    preferred: set[str] = set()
    current_section = "required"

    for line in lines:
        lowered_line = normalize_jd_text(line)

        if any(hint in lowered_line for hint in _SECTION_HINTS["preferred"]):
            current_section = "preferred"
            continue

        if any(hint in lowered_line for hint in _SECTION_HINTS["required"]):
            current_section = "required"
            continue

        line_skills = set(extract_skills(line))
        if not line_skills:
            continue

        if current_section == "preferred":
            preferred.update(line_skills)
        else:
            required.update(line_skills)

    preferred -= required
    return sorted(required), sorted(preferred)


def _extract_responsibilities(text: str) -> list[str]:
    responsibilities: list[str] = []
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    in_responsibility_block = False
    for line in lines:
        lowered = line.lower().strip()
        if "responsibilities" in lowered or "what you will do" in lowered:
            in_responsibility_block = True
            continue

        if in_responsibility_block and re.search(
            r"^(requirements|required skills|preferred skills|qualifications|skills|must have)\b",
            lowered,
        ):
            break

        if in_responsibility_block and re.match(r"^[-*•]\s+", line):
            responsibilities.append(re.sub(r"^[-*•]\s+", "", line).strip())

    return responsibilities


def _extract_certifications(text: str) -> list[str]:
    normalized = normalize_jd_text(text)
    certifications: set[str] = set()

    known = {
        "aws certified": "AWS Certified",
        "azure certified": "Azure Certified",
        "gcp certified": "GCP Certified",
        "pmp": "PMP",
        "scrum master": "Scrum Master",
    }

    for phrase, canonical in known.items():
        if phrase in normalized:
            certifications.add(canonical)

    if "certification" in normalized and not certifications:
        certifications.add("Relevant Certification")

    return sorted(certifications)


def _extract_employment_type(text: str) -> str | None:
    normalized = normalize_jd_text(text)
    for phrase, canonical in EMPLOYMENT_TYPES.items():
        if phrase in normalized:
            return canonical
    return None


def _extract_location(text: str) -> str | None:
    location_match = re.search(r"(?:location|based in)\s*:\s*([^\n]+)", text, flags=re.IGNORECASE)
    if location_match:
        return location_match.group(1).strip()

    lowered = text.lower()
    if "remote" in lowered:
        return "Remote"
    if "hybrid" in lowered:
        return "Hybrid"
    if "on-site" in lowered or "onsite" in lowered:
        return "On-Site"
    return None


def _extract_seniority(text: str) -> str | None:
    normalized = normalize_jd_text(text)
    for label, pattern in SENIORITY_PATTERNS:
        if re.search(pattern, normalized):
            return label
    return None


class JDParser:
    """Job Description parser producing structured job requirement objects."""

    def __init__(self) -> None:
        self.logger = get_logger(__name__)

    def parse(self, raw_jd: str) -> JobRequirement:
        """Parse raw JD text into a structured JobRequirement object.

        Args:
            raw_jd: Unstructured job description text.

        Returns:
            Parsed and normalized job requirement object.

        Raises:
            ValueError: If JD input is empty.
        """
        if not raw_jd or not raw_jd.strip():
            raise ValueError("Job description text is empty")

        self.logger.info("JD received length=%d", len(raw_jd))

        role = extract_role(raw_jd)
        required_skills, preferred_skills = _split_required_preferred_skills(raw_jd)
        experience = extract_experience(raw_jd)
        education_payload = extract_education(raw_jd)
        education = [item["degree"] for item in education_payload]
        certifications = _extract_certifications(raw_jd)
        responsibilities = _extract_responsibilities(raw_jd)
        employment_type = _extract_employment_type(raw_jd)
        location = _extract_location(raw_jd)
        seniority = _extract_seniority(raw_jd)

        self.logger.info("Skills extracted required=%s preferred=%s", required_skills, preferred_skills)
        self.logger.info("Experience extracted min=%s max=%s", experience["min_years"], experience["max_years"])

        result = JobRequirement(
            job_title=role,
            required_skills=required_skills,
            preferred_skills=preferred_skills,
            experience=experience,
            education=education,
            certifications=certifications,
            responsibilities=responsibilities,
            location=location,
            employment_type=employment_type,
            seniority=seniority,
        )

        self.logger.info("Final JD object generated title=%s", result.job_title)
        return result


def parse_job_description(raw_jd: str) -> dict[str, Any]:
    """Convenience function to parse a JD and return a JSON-ready dictionary.

    Args:
        raw_jd: Raw job description text.

    Returns:
        Parsed job requirement payload.
    """
    parser = JDParser()
    return parser.parse(raw_jd).to_dict()
