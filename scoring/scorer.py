from parsers.resume_parser import ParsedResume


class CandidateScorer:
    def compute(self, candidate: ParsedResume, screening_result: dict) -> float:
        skill_component = min(screening_result["skill_match_count"] / 3.0, 1.0)
        exp_component = min(candidate.experience_years / 8.0, 1.0)
        score = 0.6 * skill_component + 0.4 * exp_component
        return round(score, 3)
