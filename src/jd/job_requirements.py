from dataclasses import dataclass, field


@dataclass
class JobRequirements:

    required_skills: list[str] = field(default_factory=list)

    preferred_skills: list[str] = field(default_factory=list)

    experience_years: float = 0.0

    education: str = ""

    certifications: list[str] = field(default_factory=list)

    domains: list[str] = field(default_factory=list)

    raw_text: str = ""