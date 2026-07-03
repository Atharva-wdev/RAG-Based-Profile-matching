class CandidateClassifier:

    def classify(
        self,
        experience_years: float,
    ) -> str:

        if experience_years >= 1:

            return "Experienced"

        return "Fresher"