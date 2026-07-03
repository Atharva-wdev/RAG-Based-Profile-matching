from dataclasses import dataclass, field


@dataclass
class ResumeSections:

    candidate_name: str = ""

    designation: str = ""

    summary: str = ""

    skills: str = ""

    work_experience: str = ""

    projects: str = ""

    internships: str = ""

    education: str = ""

    certifications: str = ""

    achievements: str = ""

    publications: str = ""

    others: str = ""