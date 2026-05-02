from parsers.resume_parser import ParsedResume


class ScreeningEngine:
    def evaluate(self, candidate: ParsedResume) -> dict:
        skill_match = len({"python", "ml", "nlp"}.intersection(set(candidate.skills)))
        passes = candidate.experience_years >= 2 and skill_match >= 2
        return {
            "passes": passes,
            "skill_match_count": skill_match,
            "experience_years": candidate.experience_years,
        }
