from __future__ import annotations

import json
from pathlib import Path

import pytest

from parsers.resume_text_extractor import ResumeTextExtractor, clean_resume_text


def test_clean_resume_text_normalizes_bullets_and_headings() -> None:
    raw = "EXPERIENCE\n• Built APIs\n  - Improved latency\n\nSKILLS\nPython  \n"
    cleaned = clean_resume_text(raw)

    assert "Experience:\n" in cleaned
    assert "- Built APIs\n" in cleaned
    assert "- Improved latency\n" in cleaned
    assert "Skills:\n" in cleaned
    assert "Python\n" in cleaned


def test_extractor_writes_structured_outputs_for_txt(tmp_path: Path) -> None:
    resume_path = tmp_path / "resume.txt"
    resume_path.write_text("EXPERIENCE\n• Did thing\n", encoding="utf-8")

    extractor = ResumeTextExtractor()
    extracted = extractor.extract_from_path(resume_path)
    written = extractor.write_structured_outputs(extracted, tmp_path / "out")

    json_path = Path(written["json"])
    txt_path = Path(written["cleaned_text"])

    payload = json.loads(json_path.read_text(encoding="utf-8"))
    assert payload["source_format"] == "txt"
    assert "cleaned_text" in payload
    assert txt_path.read_text(encoding="utf-8").endswith("\n")


def test_extractor_reads_docx(tmp_path: Path) -> None:
    docx = pytest.importorskip("docx")  # type: ignore

    p = tmp_path / "resume.docx"
    d = docx.Document()
    d.add_paragraph("EXPERIENCE")
    d.add_paragraph("• Built systems")
    table = d.add_table(rows=1, cols=2)
    table.rows[0].cells[0].text = "Skills"
    table.rows[0].cells[1].text = "Python, SQL"
    d.save(str(p))

    extractor = ResumeTextExtractor()
    extracted = extractor.extract_from_path(p)

    assert "Experience:" in extracted.cleaned_text
    assert "- Built systems" in extracted.cleaned_text
    assert "Skills | Python, SQL" in extracted.cleaned_text

