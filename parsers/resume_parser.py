from dataclasses import dataclass

from utils.logging_config import get_logger


@dataclass
class ParsedResume:
    name: str
    skills: list[str]
    experience_years: int


class ResumeParser:
    def __init__(self) -> None:
        self.logger = get_logger(__name__)

    def parse(self, raw_profile: dict) -> ParsedResume:
        self.logger.info("Parsing candidate profile")
        return ParsedResume(
            name=raw_profile.get("name", "Unknown"),
            skills=raw_profile.get("skills", []),
            experience_years=int(raw_profile.get("experience_years", 0)),
        )
