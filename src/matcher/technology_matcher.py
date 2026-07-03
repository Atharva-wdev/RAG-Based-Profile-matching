import re

from knowledge.technologies import TECHNOLOGIES


class TechnologyMatcher:

    def __init__(self):

        self.patterns = []

        for technology in TECHNOLOGIES:

            compiled_patterns = []

            for alias in technology.aliases:

                alias = alias.lower().strip()

                escaped = re.escape(alias)

                pattern = re.compile(
                    rf"(?<![A-Za-z0-9]){escaped}(?![A-Za-z0-9])",
                    re.IGNORECASE,
                )

                compiled_patterns.append(pattern)

            self.patterns.append(
                (
                    technology.name,
                    compiled_patterns,
                )
            )

    def extract(
        self,
        text: str,
    ) -> list[str]:

        if not text:
            return []

        detected = set()

        for technology_name, patterns in self.patterns:

            for pattern in patterns:

                if pattern.search(text):

                    detected.add(
                        technology_name
                    )

                    break

        return sorted(detected)