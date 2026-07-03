from matcher.technology_matcher import TechnologyMatcher


class SkillExtractor:

    def __init__(self):

        self.matcher = TechnologyMatcher()

    def extract(
        self,
        text: str,
    ) -> list[str]:

        return self.matcher.extract(text)

    def build_effective_skills(

        self,

        skills,

        project_skills,

        internship_skills,

    ):

        merged = set()

        merged.update(skills)

        merged.update(project_skills)

        merged.update(internship_skills)

        return sorted(merged)