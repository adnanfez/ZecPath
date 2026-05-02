from interview_ai.interviewer import InterviewPlanner
from parsers.resume_parser import ResumeParser
from scoring.scorer import CandidateScorer
from screening_ai.screener import ScreeningEngine
from utils.logging_config import get_logger


class ATSWorkflow:
    def __init__(
        self,
        parser: ResumeParser,
        screening: ScreeningEngine,
        interviewer: InterviewPlanner,
        scorer: CandidateScorer,
    ) -> None:
        self.parser = parser
        self.screening = screening
        self.interviewer = interviewer
        self.scorer = scorer
        self.logger = get_logger(__name__)

    def process_candidate(self, raw_profile: dict) -> dict:
        parsed = self.parser.parse(raw_profile)
        screening_result = self.screening.evaluate(parsed)
        interview_plan = self.interviewer.build_plan(parsed, screening_result)
        final_score = self.scorer.compute(parsed, screening_result)

        self.logger.info(
            "Processed candidate name=%s score=%.3f", parsed.name, final_score
        )
        return {
            "candidate": parsed.name,
            "screening": screening_result,
            "interview_plan": interview_plan,
            "score": final_score,
        }
