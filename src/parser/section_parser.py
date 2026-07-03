import re

from knowledge.section_aliases import SECTION_ALIASES


class SectionParser:

    def __init__(self):

        self.alias_map = {}

        for section, aliases in SECTION_ALIASES.items():

            for alias in aliases:

                self.alias_map[
                    self._normalize(alias)
                ] = section

    def parse(self, text: str) -> dict:

        lines = text.splitlines()

        section_positions = []

        for index, line in enumerate(lines):

            normalized = self._normalize(line)

            if normalized in self.alias_map:

                section_positions.append(
                    (
                        index,
                        self.alias_map[normalized],
                    )
                )

        section_positions.append(
            (
                len(lines),
                None,
            )
        )

        sections = {
            section: ""
            for section in SECTION_ALIASES.keys()
        }

        sections["others"] = ""

        if not section_positions:

            sections["others"] = text

            return sections

        first_heading = section_positions[0][0]

        sections["others"] = "\n".join(
            lines[:first_heading]
        ).strip()

        for i in range(
            len(section_positions) - 1
        ):

            start_index = section_positions[i][0]

            end_index = section_positions[i + 1][0]

            section_name = section_positions[i][1]

            content = "\n".join(
                lines[start_index + 1 : end_index]
            ).strip()

            sections[section_name] = content

        return sections

    @staticmethod
    def _normalize(value: str):

        value = value.lower()

        value = value.replace(":", "")

        value = re.sub(
            r"\s+",
            " ",
            value,
        )

        return value.strip()