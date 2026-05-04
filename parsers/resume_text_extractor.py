from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from utils.logging_config import get_logger


@dataclass(frozen=True)
class ExtractedResumeText:
    source_path: str
    source_format: str  # pdf | docx | txt | unknown
    raw_text: str
    cleaned_text: str


class UnsupportedResumeFormatError(ValueError):
    pass


class ResumeTextExtractor:
    """
    Reads PDF/DOCX resumes, extracts text, and normalizes it to a stable,
    model-friendly representation.
    """

    def __init__(self) -> None:
        self.logger = get_logger(__name__)

    def extract_from_path(self, path: str | Path) -> ExtractedResumeText:
        p = Path(path)
        if not p.exists():
            raise FileNotFoundError(str(p))

        fmt = p.suffix.lower().lstrip(".")
        if fmt == "pdf":
            raw = self._read_pdf(p)
        elif fmt == "docx":
            raw = self._read_docx(p)
        elif fmt == "txt":
            raw = p.read_text(encoding="utf-8", errors="replace")
        else:
            raise UnsupportedResumeFormatError(f"Unsupported resume format: {p.suffix}")

        cleaned = clean_resume_text(raw)
        return ExtractedResumeText(
            source_path=str(p),
            source_format=fmt if fmt in {"pdf", "docx", "txt"} else "unknown",
            raw_text=raw,
            cleaned_text=cleaned,
        )

    def write_structured_outputs(
        self, extracted: ExtractedResumeText, output_dir: str | Path
    ) -> dict[str, str]:
        """
        Writes:
          - extracted.json (raw + cleaned, with provenance)
          - cleaned.txt (cleaned only)

        Returns a small dict of written file paths.
        """
        out_dir = Path(output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

        stem = Path(extracted.source_path).stem
        json_path = out_dir / f"{stem}.extracted.json"
        txt_path = out_dir / f"{stem}.cleaned.txt"

        payload = {
            "source_path": extracted.source_path,
            "source_format": extracted.source_format,
            "raw_text": extracted.raw_text,
            "cleaned_text": extracted.cleaned_text,
        }

        json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        txt_path.write_text(extracted.cleaned_text, encoding="utf-8")

        self.logger.info("Wrote extracted resume outputs: %s", json_path)
        return {"json": str(json_path), "cleaned_text": str(txt_path)}

    def _read_pdf(self, path: Path) -> str:
        # pdfplumber tends to perform better on columns/tables than pure text extractors.
        try:
            import pdfplumber  # type: ignore[import-not-found]
        except Exception as e:  # pragma: no cover
            raise RuntimeError(
                "Missing dependency for PDF parsing: pdfplumber"
            ) from e

        self.logger.info("Extracting text from PDF: %s", path)
        parts: list[str] = []
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                # extract_text(x_tolerance, y_tolerance) helps with multi-column layouts.
                text = page.extract_text(x_tolerance=2, y_tolerance=2) or ""
                parts.append(text)
        return "\n".join(parts).strip()

    def _read_docx(self, path: Path) -> str:
        try:
            import docx  # type: ignore[import-not-found]
        except Exception as e:  # pragma: no cover
            raise RuntimeError(
                "Missing dependency for DOCX parsing: python-docx"
            ) from e

        self.logger.info("Extracting text from DOCX: %s", path)
        document = docx.Document(str(path))

        parts: list[str] = []

        # Paragraphs
        for para in document.paragraphs:
            text = (para.text or "").strip()
            if text:
                parts.append(text)

        # Tables (common for two-column layouts / skill matrices)
        for table in document.tables:
            for row in table.rows:
                cells = [((cell.text or "").strip()) for cell in row.cells]
                cells = [c for c in cells if c]
                if cells:
                    parts.append(" | ".join(cells))

        return "\n".join(parts).strip()


_BULLET_RE = re.compile(r"^[\s\u00A0]*(?:[•●▪◦‣⁃-]|\(\d+\)|\d+[.)])\s+")
_HEADING_CANDIDATE_RE = re.compile(r"^[A-Z][A-Z &/]+$")
_EXCESS_SPACE_RE = re.compile(r"[ \t]{2,}")


def clean_resume_text(text: str) -> str:
    """
    Produces stable, model-friendly text:
      - Unicode normalization (NFKC)
      - Removes control characters and excessive whitespace
      - Normalizes bullets to "- "
      - Normalizes section headings to Title Case + trailing ":"
    """
    if not text:
        return ""

    # Normalize unicode (e.g., fancy quotes, ligatures, fullwidth chars).
    t = unicodedata.normalize("NFKC", text)

    # Standardize newlines.
    t = t.replace("\r\n", "\n").replace("\r", "\n")

    # Drop control chars except newline and tab.
    t = "".join(ch for ch in t if (ch == "\n" or ch == "\t" or unicodedata.category(ch)[0] != "C"))

    lines_in = [ln.strip().replace("\u00A0", " ") for ln in t.split("\n")]
    lines_out: list[str] = []

    for ln in lines_in:
        if not ln:
            lines_out.append("")
            continue

        ln = _EXCESS_SPACE_RE.sub(" ", ln)
        ln = _normalize_bullet_line(ln)
        ln = _normalize_heading_line(ln)
        ln = _strip_noise_symbols(ln)
        lines_out.append(ln)

    # Collapse excessive blank lines.
    cleaned: list[str] = []
    blank_run = 0
    for ln in lines_out:
        if ln == "":
            blank_run += 1
            if blank_run <= 2:
                cleaned.append("")
        else:
            blank_run = 0
            cleaned.append(ln)

    return "\n".join(cleaned).strip() + "\n"


def _normalize_bullet_line(line: str) -> str:
    if _BULLET_RE.match(line):
        return _BULLET_RE.sub("- ", line)
    return line


def _normalize_heading_line(line: str) -> str:
    # Heuristic: a full line in ALL CAPS (with spaces/&/slashes) is likely a section heading.
    candidate = line.strip(": ").strip()
    if len(candidate) >= 4 and _HEADING_CANDIDATE_RE.match(candidate):
        title = candidate.title()
        return f"{title}:"
    return line


def _strip_noise_symbols(line: str) -> str:
    # Remove common "layout" glyphs that show up in PDF extraction.
    # Keep pipes because we use them when linearizing DOCX tables.
    line = line.replace("•", "•")  # no-op but documents intent
    line = line.replace("�", "")
    line = re.sub(r"[•●▪◦‣⁃]{2,}", "•", line)
    return line.strip()

