from knowledge.certifications import CERTIFICATIONS


class CertificationExtractor:

    def extract(self, text: str) -> list[str]:

        if not text:
            return []

        found = set()

        lower = text.lower()

        for certification in CERTIFICATIONS:

            if certification.lower() in lower:

                found.add(certification)

        return sorted(found)