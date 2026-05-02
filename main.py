from ats_engine.engine import ATSWorkflow
from parsers.resume_parser import ResumeParser
from screening_ai.screener import ScreeningEngine
from interview_ai.interviewer import InterviewPlanner
from scoring.scorer import CandidateScorer
from utils.logging_config import get_logger, setup_logging


def run_demo() -> dict:
    setup_logging()
    logger = get_logger(__name__)

    parser = ResumeParser()
    screening = ScreeningEngine()
    interviewer = InterviewPlanner()
    scorer = CandidateScorer()
    workflow = ATSWorkflow(parser, screening, interviewer, scorer)

    candidate_profile = {
        "name": "Alex Doe",
        "skills": ["python", "ml", "nlp"],
        "experience_years": 4,
    }

    result = workflow.process_candidate(candidate_profile)
    logger.info("Demo pipeline completed for candidate=%s", candidate_profile["name"])
    return result


if __name__ == "__main__":
    output = run_demo()
    print(output)
