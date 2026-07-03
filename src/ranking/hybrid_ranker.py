from ranking.ranked_candidate import RankedCandidate


class HybridRanker:
    """
    Hybrid ranking combines:

    1. Semantic Similarity
    2. Skill Matching
    3. Experience Matching
    4. Education Matching
    5. Certification Matching
    """

    SEMANTIC_WEIGHT = 40
    SKILL_WEIGHT = 35
    EXPERIENCE_WEIGHT = 15
    EDUCATION_WEIGHT = 5
    CERTIFICATION_WEIGHT = 5

    def rank(
        self,
        search_results,
        requirements,
    ):

        ranked_candidates = []

        documents = search_results["documents"][0]
        metadatas = search_results["metadatas"][0]
        distances = search_results["distances"][0]

        processed_resumes = set()

        for document, metadata, distance in zip(
            documents,
            metadatas,
            distances,
        ):

            resume_name = metadata["resume_name"]

            # Only keep best chunk of each resume
            if resume_name in processed_resumes:
                continue

            processed_resumes.add(resume_name)

            # ----------------------------------------------------
            # Semantic Score
            # ----------------------------------------------------

            semantic_score = max(
                0,
                (1 - distance),
            ) * self.SEMANTIC_WEIGHT

            # ----------------------------------------------------
            # Skill Score
            # ----------------------------------------------------

            candidate_skills = {

                skill.strip()

                for skill in metadata["skills"].split(",")

                if skill.strip()

            }

            required_skills = set(
                requirements.required_skills
            )

            matched_skills = sorted(
                candidate_skills & required_skills
            )

            missing_skills = sorted(
                required_skills - candidate_skills
            )

            if required_skills:

                skill_score = (

                    len(matched_skills)

                    / len(required_skills)

                ) * self.SKILL_WEIGHT

            else:

                skill_score = self.SKILL_WEIGHT

            # ----------------------------------------------------
            # Experience Score
            # ----------------------------------------------------

            candidate_experience = float(
                metadata["experience_years"]
            )

            required_experience = (
                requirements.experience_years
            )

            if required_experience == 0:

                experience_score = self.EXPERIENCE_WEIGHT

            elif candidate_experience >= required_experience:

                experience_score = self.EXPERIENCE_WEIGHT

            else:

                experience_score = (

                    candidate_experience

                    / required_experience

                ) * self.EXPERIENCE_WEIGHT

            # ----------------------------------------------------
            # Education Score
            # ----------------------------------------------------

            education_score = 0

            if requirements.education:

                if (
                    metadata["degree"]
                    == requirements.education
                ):
                    education_score = self.EDUCATION_WEIGHT

            # ----------------------------------------------------
            # Certification Score
            # ----------------------------------------------------

            certification_score = 0

            candidate_certifications = {

                value.strip()

                for value in metadata["certifications"].split(",")

                if value.strip()

            }

            required_certifications = set(
                requirements.certifications
            )

            if not required_certifications:

                certification_score = self.CERTIFICATION_WEIGHT

            elif candidate_certifications & required_certifications:

                certification_score = self.CERTIFICATION_WEIGHT

            # ----------------------------------------------------
            # Bonus Score
            # ----------------------------------------------------

            bonus = 0

            if len(matched_skills) >= 8:

                bonus = 5

            elif len(matched_skills) >= 5:

                bonus = 3

            elif len(matched_skills) >= 3:

                bonus = 1

            # ----------------------------------------------------
            # Final Score
            # ----------------------------------------------------

            total_score = (

                semantic_score

                + skill_score

                + experience_score

                + education_score

                + certification_score

                + bonus

            )

            total_score = min(
                100,
                round(total_score, 2),
            )

            # ----------------------------------------------------
            # Explanation
            # ----------------------------------------------------

            explanation = (
                f"Matched {len(matched_skills)} of "
                f"{len(required_skills)} required skills. "
                f"Candidate has "
                f"{candidate_experience:.1f} years experience "
                f"(Required: {required_experience:.1f}). "
                f"Missing Skills: "
                f"{', '.join(missing_skills) if missing_skills else 'None'}."
            )

            ranked_candidates.append(

                RankedCandidate(

                    candidate_name=metadata["candidate_name"],

                    resume_name=resume_name,

                    designation=metadata["designation"],

                    candidate_type=metadata["candidate_type"],

                    experience_years=candidate_experience,

                    matched_skills=matched_skills,

                    missing_skills=missing_skills,

                    score=total_score,

                    semantic_score=round(
                        semantic_score,
                        2,
                    ),

                    skill_score=round(
                        skill_score,
                        2,
                    ),

                    experience_score=round(
                        experience_score,
                        2,
                    ),

                    education_score=round(
                        education_score,
                        2,
                    ),

                    certification_score=round(
                        certification_score,
                        2,
                    ),

                    explanation=explanation,

                )

            )

        ranked_candidates.sort(
            key=lambda candidate: candidate.score,
            reverse=True,
        )

        return ranked_candidates