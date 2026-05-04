from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from parsers.resume_text_extractor import ExtractedResumeText, ResumeTextExtractor
from utils.logging_config import get_logger


@dataclass(frozen=True)
class ResumeExtractionResult:
    extracted: ExtractedResumeText
    written_paths: dict[str, str]


class ResumeExtractionEngine:
    """
    Convenience wrapper around `ResumeTextExtractor` that:
      - extracts text from a resume file
      - writes structured outputs into a directory
    """

    def __init__(self, output_dir: str | Path = "data/extracted_resumes") -> None:
        self.logger = get_logger(__name__)
        self.output_dir = Path(output_dir)
        self.extractor = ResumeTextExtractor()

    def process_file(self, resume_path: str | Path) -> ResumeExtractionResult:
        extracted = self.extractor.extract_from_path(resume_path)
        written = self.extractor.write_structured_outputs(extracted, self.output_dir)
        self.logger.info("Resume extraction completed: %s", resume_path)
        return ResumeExtractionResult(extracted=extracted, written_paths=written)

