import json
from pathlib import Path


class ResultFormatter:
    """
    Converts ranked candidates into a structured JSON report.
    """

    def format(self, ranked_candidates):

        results = []

        for rank, candidate in enumerate(
            ranked_candidates,
            start=1,
        ):

            results.append(

                {

                    "rank": rank,

                    "candidate_name": candidate.candidate_name,

                    "resume_name": candidate.resume_name,

                    "designation": candidate.designation,

                    "candidate_type": candidate.candidate_type,

                    "experience_years": candidate.experience_years,

                    "overall_score": candidate.score,

                    "score_breakdown": {

                        "semantic_score": candidate.semantic_score,

                        "skill_score": candidate.skill_score,

                        "experience_score": candidate.experience_score,

                        "education_score": candidate.education_score,

                        "certification_score": candidate.certification_score,

                    },

                    "matched_skills": candidate.matched_skills,

                    "missing_skills": candidate.missing_skills,

                    "explanation": candidate.explanation,

                }

            )

        return results

    def save(
        self,
        ranked_candidates,
    ):

        output_directory = Path("output")

        output_directory.mkdir(
            exist_ok=True
        )

        output_file = (
            output_directory
            / "ranked_candidates.json"
        )

        with output_file.open(
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(

                self.format(
                    ranked_candidates
                ),

                file,

                indent=4,

                ensure_ascii=False,

            )

        return output_file