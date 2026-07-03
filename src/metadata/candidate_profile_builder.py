from parser.candidate_metadata import CandidateMetadata

from metadata.skill_extractor import SkillExtractor
from metadata.experience_extractor import ExperienceExtractor
from metadata.education_extractor import EducationExtractor
from metadata.certification_extractor import CertificationExtractor
from metadata.domain_extractor import DomainExtractor
from metadata.candidate_classifier import CandidateClassifier


class CandidateProfileBuilder:

    def __init__(self):

        self.skill_extractor = SkillExtractor()

        self.experience_extractor = ExperienceExtractor()

        self.education_extractor = EducationExtractor()

        self.certification_extractor = CertificationExtractor()

        self.domain_extractor = DomainExtractor()

        self.classifier = CandidateClassifier()

    def build(self, sections):

        resume_skills = self.skill_extractor.extract(
            sections.skills
        )

        project_skills = self.skill_extractor.extract(
            sections.projects
        )

        internship_skills = self.skill_extractor.extract(
            sections.internships
        )

        effective_skills = self.skill_extractor.build_effective_skills(
            resume_skills,
            project_skills,
            internship_skills,
        )

        experience = self.experience_extractor.extract(
            sections.work_experience
        )

        education = self.education_extractor.extract(
            sections.education
        )

        certifications = self.certification_extractor.extract(
            sections.certifications
        )

        domains = self.domain_extractor.extract(
            sections.projects
        )

        candidate_type = self.classifier.classify(
            experience
        )

        return CandidateMetadata(

            candidate_name=sections.candidate_name,

            designation=sections.designation,

            candidate_type=candidate_type,

            experience_years=experience,

            degree=education["degree"],

            university=education["university"],

            skills=resume_skills,

            project_technologies=project_skills,

            internship_technologies=internship_skills,

            effective_skills=effective_skills,

            project_domains=domains,

            certifications=certifications,
        )
    