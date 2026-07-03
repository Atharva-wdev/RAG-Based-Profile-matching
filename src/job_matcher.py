from pathlib import Path

from jd.job_description_parser import JobDescriptionParser
from ranking.hybrid_ranker import HybridRanker
from ranking.result_formatter import ResultFormatter
from retrieval.semantic_search import SemanticSearch
from vectordb.chroma_store import ChromaStore


def print_header():

    print("=" * 100)
    print("RAG BASED PROFILE MATCHING SYSTEM")
    print("=" * 100)


def load_job_description():

    jd_path = Path("data/job_descriptions/jd.txt")

    if not jd_path.exists():

        raise FileNotFoundError(
            f"Job description not found: {jd_path}"
        )

    return jd_path.read_text(
        encoding="utf-8"
    )


def print_job_requirements(requirements):

    print("\nJOB REQUIREMENTS")
    print("-" * 80)

    print(
        "Required Skills :",
        ", ".join(requirements.required_skills)
        if requirements.required_skills
        else "None",
    )

    print(
        "Experience      :",
        requirements.experience_years,
        "Years",
    )

    print(
        "Education       :",
        requirements.education
        if requirements.education
        else "Not Specified",
    )

    print(
        "Domains         :",
        ", ".join(requirements.domains)
        if requirements.domains
        else "None",
    )

    print(
        "Certifications  :",
        ", ".join(requirements.certifications)
        if requirements.certifications
        else "None",
    )


def print_results(ranked_candidates):

    print("\n")
    print("=" * 100)
    print("TOP MATCHED CANDIDATES")
    print("=" * 100)

    if not ranked_candidates:

        print("\nNo matching candidates found.\n")
        return

    for index, candidate in enumerate(
        ranked_candidates,
        start=1,
    ):

        print(f"\nRank #{index}")
        print("-" * 80)

        print(
            f"Candidate        : {candidate.candidate_name}"
        )

        print(
            f"Resume           : {candidate.resume_name}"
        )

        print(
            f"Designation      : {candidate.designation}"
        )

        print(
            f"Candidate Type   : {candidate.candidate_type}"
        )

        print(
            f"Experience       : {candidate.experience_years} Years"
        )

        print(
            f"Overall Score    : {candidate.score}/100"
        )

        print(
            f"Semantic Score   : {candidate.semantic_score:.2f}"
        )

        print(
            f"Skill Score      : {candidate.skill_score:.2f}"
        )

        print(
            f"Experience Score : {candidate.experience_score:.2f}"
        )

        print(
            f"Education Score  : {candidate.education_score:.2f}"
        )

        print(
            f"Certification    : {candidate.certification_score:.2f}"
        )

        print(
            "Matched Skills   :",
            ", ".join(candidate.matched_skills)
            if candidate.matched_skills
            else "None",
        )

        print(
            "Missing Skills   :",
            ", ".join(candidate.missing_skills)
            if candidate.missing_skills
            else "None",
        )

        print("\nExplanation:")

        print(candidate.explanation)

        print("-" * 80)


def main():

    print_header()

    print("\nLoading Job Description...")

    jd_text = load_job_description()

    parser = JobDescriptionParser()

    requirements = parser.parse(jd_text)

    print_job_requirements(requirements)

    print("\nRunning Semantic Search...")

    vector_store = ChromaStore()

    search_engine = SemanticSearch(
        vector_store
    )

    search_results = search_engine.search(
        jd_text,
        top_k=10,
    )

    print("Ranking Candidates...")

    ranker = HybridRanker()

    ranked_candidates = ranker.rank(
        search_results,
        requirements,
    )

    print_results(
        ranked_candidates
    )

    formatter = ResultFormatter()

    output_path = formatter.save(
        ranked_candidates
    )

    print("\n")
    print("=" * 100)

    print(
        f"Results exported successfully to:\n{output_path}"
    )

    print("=" * 100)


if __name__ == "__main__":
    main()