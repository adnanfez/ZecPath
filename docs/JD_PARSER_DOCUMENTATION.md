# JD Parser Documentation

## 1. Overview

The JD Parser converts raw, unstructured job descriptions into structured job requirement objects consumed by ATS AI, Candidate Matching AI, Screening AI, and Decision AI modules.

Core implementation is in `ats_engine/jd_parser.py`.

## 2. Architecture

The module follows a functional-core parser design:

- `normalize_jd_text()` normalizes and standardizes JD text.
- `normalize_skill_name()` maps skill aliases to canonical labels.
- `extract_skills()` detects known skills from a controlled vocabulary.
- `extract_role()` maps role mentions to canonical job titles.
- `extract_experience()` parses years-of-experience expressions.
- `extract_education()` extracts degree requirements.
- `JDParser.parse()` orchestrates all extractors and returns a `JobRequirement` object.

Main object:

- `JobRequirement` dataclass with JSON-ready `to_dict()` output.

## 3. Extraction Pipeline

1. Receive raw JD text.
2. Log JD metadata.
3. Normalize text for stable pattern matching.
4. Extract role, skills, experience, education, certifications, responsibilities, location, employment type, and seniority.
5. Build `JobRequirement` object.
6. Log extraction summary and final object metadata.

## 4. Skill Detection Strategy

- Uses a reusable synonym dictionary (`SKILL_SYNONYMS`).
- Supports programming, AI/ML, data, cloud, DevOps, web, and soft skills.
- Converts aliases (for example `K8s`, `PyTorch Framework`, `Amazon Web Services`) into canonical names.
- Produces deduplicated, sorted skill lists.

## 5. Role Detection Strategy

- Uses canonical role patterns (`ROLE_PATTERNS`) with variant matching.
- Prefers explicit fields such as `Job Title:` or `Role:` when present.
- Supports variation handling, for example `Python Developer` mapping to `Backend Engineer`.

## 6. Experience Parsing Logic

Supported patterns include:

- `3+ years`
- `Minimum 5 years`
- `2-4 years`

Output shape:

```json
{
  "min_years": 3,
  "max_years": null
}
```

## 7. Sample Input

Five realistic sample JDs are stored in:

- `data/sample_jds.json`

Roles included:

1. Software Engineer
2. Data Scientist
3. AI Engineer
4. HR Executive
5. Marketing Manager

## 8. Sample Output

Generated outputs are stored in:

- `data/sample_jd_outputs.json`

Output object includes:

- `job_title`
- `required_skills`
- `preferred_skills`
- `experience`
- `education`
- `certifications`
- `responsibilities`
- `location`
- `employment_type`
- `seniority`

## 9. Future Improvements

1. Add NER/transformer-based extraction for richer semantic understanding.
2. Introduce confidence scores per extracted field.
3. Expand location parsing with geo-entity normalization.
4. Add multilingual JD support.
5. Add domain-specific vocabularies per industry.
6. Add fuzzy matching for typo-tolerant skill detection.
