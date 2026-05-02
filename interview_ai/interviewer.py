from parsers.resume_parser import ParsedResume


class InterviewPlanner:
    def build_plan(self, candidate: ParsedResume, screening_result: dict) -> list[dict]:
        if not screening_result["passes"]:
            return [
                {
                    "round": 1,
                    "focus": "Foundational skills check",
                    "duration_minutes": 20,
                }
            ]

        return [
            {"round": 1, "focus": "Technical deep-dive", "duration_minutes": 45},
            {"round": 2, "focus": "System design", "duration_minutes": 45},
            {"round": 3, "focus": "Behavioral fit", "duration_minutes": 30},
        ]
