from __future__ import annotations

from pathlib import Path

from ats_engine.resume_extraction_engine import ResumeExtractionEngine


def test_engine_process_file_writes_outputs(tmp_path: Path) -> None:
    resume = tmp_path / "r.txt"
    resume.write_text("SKILLS\n• Python\n", encoding="utf-8")

    engine = ResumeExtractionEngine(output_dir=tmp_path / "out")
    result = engine.process_file(resume)

    assert result.written_paths["json"].endswith(".extracted.json")
    assert Path(result.written_paths["json"]).exists()
    assert Path(result.written_paths["cleaned_text"]).exists()

