# AI System Repository

A modular Python foundation for building and scaling an AI-based hiring workflow.

## Project Layout

- `data/`: Input and generated data artifacts.
- `parsers/`: Resume and document parsing modules.
- `ats_engine/`: ATS workflow orchestration.
- `screening_ai/`: Candidate screening logic.
- `interview_ai/`: Interview generation and recommendation logic.
- `scoring/`: Candidate scoring and ranking.
- `utils/`: Shared helpers (logging, config, common utilities).
- `tests/`: Unit and integration tests.

## Quick Start

1. Create and activate virtual environment:

```powershell
c:/python314/python.exe -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

3. Run sample pipeline:

```powershell
.\.venv\Scripts\python.exe main.py
```

4. Run tests:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

## Logging

- Logs are written to `logs/ai_system.log`.
- Logging is configured in `utils/logging_config.py`.

## Code Standards

See `CODE_STANDARDS.md` for style, testing, and documentation conventions.

## GitHub Repository Setup

Local git repository is initialized in this folder. To push to GitHub:

```powershell
git remote add origin <your-github-repo-url>
git branch -M main
git add .
git commit -m "Initial AI system scaffold"
git push -u origin main
```
