import re


class ExperienceExtractor:

    EXPERIENCE_PATTERN = re.compile(

        r"(\d+(?:\.\d+)?)\+?\s*(?:years|year|yrs|yr)",

        re.IGNORECASE,

    )

    def extract(
        self,
        text: str,
    ) -> float:

        if not text:
            return 0.0

        years = []

        for match in self.EXPERIENCE_PATTERN.finditer(text):

            try:

                years.append(
                    float(match.group(1))
                )

            except ValueError:

                pass

        if years:
            return max(years)

        return self._estimate_from_date_ranges(text)

    def _estimate_from_date_ranges(
        self,
        text: str,
    ) -> float:

        year_pattern = re.compile(
            r"(20\d{2}|19\d{2})"
        )

        years = []

        for match in year_pattern.finditer(text):

            years.append(
                int(match.group())
            )

        if len(years) < 2:
            return 0.0

        start = min(years)

        end = max(years)

        estimated = end - start

        if estimated < 0:
            return 0.0

        return float(estimated)