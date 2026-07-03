from dataclasses import dataclass, field


@dataclass
class RankedCandidate:

    candidate_name: str

    resume_name: str

    designation: str

    candidate_type: str

    experience_years: float

    matched_skills: list[str] = field(default_factory=list)

    missing_skills: list[str] = field(default_factory=list)

    score: float = 0.0

    semantic_score: float = 0.0

    skill_score: float = 0.0

    experience_score: float = 0.0

    education_score: float = 0.0

    certification_score: float = 0.0

    explanation: str = ""