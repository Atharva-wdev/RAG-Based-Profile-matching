import re

from matcher.technology_matcher import TechnologyMatcher
from metadata.domain_extractor import DomainExtractor
from metadata.certification_extractor import CertificationExtractor
from metadata.education_extractor import EducationExtractor

from jd.job_requirements import JobRequirements


class JobDescriptionParser:

    EXPERIENCE_PATTERN = re.compile(
        r"(\d+(?:\.\d+)?)\+?\s*(?:years|year|yrs|yr)",
        re.IGNORECASE,
    )

    def __init__(self):

        self.skill_matcher = TechnologyMatcher()

        self.domain_extractor = DomainExtractor()

        self.education_extractor = EducationExtractor()

        self.certification_extractor = CertificationExtractor()

    def parse(
        self,
        jd_text: str,
    ) -> JobRequirements:

        requirements = JobRequirements()

        requirements.raw_text = jd_text

        requirements.required_skills = self.skill_matcher.extract(
            jd_text
        )

        requirements.preferred_skills = []

        requirements.domains = self.domain_extractor.extract(
            jd_text
        )

        requirements.certifications = self.certification_extractor.extract(
            jd_text
        )

        education = self.education_extractor.extract(
            jd_text
        )

        requirements.education = education["degree"]

        experience = self.EXPERIENCE_PATTERN.search(
            jd_text
        )

        if experience:

            requirements.experience_years = float(
                experience.group(1)
            )

        return requirements