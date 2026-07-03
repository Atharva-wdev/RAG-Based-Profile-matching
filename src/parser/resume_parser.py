from parser.models import ResumeSections
from parser.header_parser import HeaderParser
from parser.section_parser import SectionParser


class ResumeParser:

    def __init__(self):

        self.header_parser = HeaderParser()

        self.section_parser = SectionParser()

    def parse(
        self,
        text: str,
    ) -> ResumeSections:

        parsed_sections = self.section_parser.parse(
            text
        )

        header = self.header_parser.parse(
            parsed_sections["others"]
        )

        return ResumeSections(

            candidate_name=header.candidate_name,

            designation=header.designation,

            summary=parsed_sections["summary"],

            skills=parsed_sections["skills"],

            work_experience=parsed_sections[
                "work_experience"
            ],

            projects=parsed_sections["projects"],

            internships=parsed_sections[
                "internships"
            ],

            education=parsed_sections["education"],

            certifications=parsed_sections[
                "certifications"
            ],

            achievements=parsed_sections[
                "achievements"
            ],

            publications=parsed_sections[
                "publications"
            ],

            others=parsed_sections["others"],
        )