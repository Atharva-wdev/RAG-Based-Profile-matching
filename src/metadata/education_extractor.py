from knowledge.education import DEGREES


class EducationExtractor:

    def extract(self, text: str) -> dict:

        if not text:

            return {
                "degree": "",
                "university": "",
            }

        degree = ""

        lower = text.lower()

        for item in DEGREES:

            if item.lower() in lower:

                degree = item

                break

        university = ""

        keywords = (
            "university",
            "college",
            "institute",
            "school",
        )

        for line in text.splitlines():

            value = line.strip()

            if not value:
                continue

            if any(keyword in value.lower() for keyword in keywords):

                university = value

                break

        return {
            "degree": degree,
            "university": university,
        }