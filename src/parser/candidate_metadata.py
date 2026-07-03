from dataclasses import dataclass, field


@dataclass
class CandidateMetadata:

    candidate_name: str

    designation: str

    candidate_type: str

    experience_years: float

    degree: str

    university: str

    skills: list[str] = field(default_factory=list)

    project_technologies: list[str] = field(default_factory=list)

    internship_technologies: list[str] = field(default_factory=list)

    effective_skills: list[str] = field(default_factory=list)

    project_domains: list[str] = field(default_factory=list)

    certifications: list[str] = field(default_factory=list)