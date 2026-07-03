from config import (
    EMBEDDING_MODEL,
    RESUME_DIR,
)

from chunking.resume_chunker import ResumeChunker
from embeddings.embedding_generator import EmbeddingGenerator
from loaders.resume_loader import ResumeLoader
from metadata.candidate_profile_builder import CandidateProfileBuilder
from parser.resume_parser import ResumeParser
from vectordb.chroma_store import ChromaStore


def main():

    print("=" * 80)
    print("Resume Indexing Started")
    print("=" * 80)

    loader = ResumeLoader(RESUME_DIR)

    parser = ResumeParser()

    profile_builder = CandidateProfileBuilder()

    chunker = ResumeChunker()

    embedding_generator = EmbeddingGenerator(
        EMBEDDING_MODEL
    )

    vector_store = ChromaStore()

    vector_store.clear()

    ids = []

    documents = []

    embeddings = []

    metadatas = []

    chunk_counter = 0

    resumes = loader.load()

    print(f"\nResumes Found : {len(resumes)}")

    for resume in resumes:

        print(f"\nProcessing : {resume['file_name']}")

        sections = parser.parse(
            resume["text"]
        )

        profile = profile_builder.build(
            sections
        )

        chunks = chunker.chunk(
            resume["text"]
        )

        chunk_embeddings = embedding_generator.generate(
            chunks
        )

        print(f"Chunks Created : {len(chunks)}")

        for index, chunk in enumerate(chunks):

            ids.append(
                f"chunk_{chunk_counter}"
            )

            documents.append(chunk)

            embeddings.append(
                chunk_embeddings[index]
            )

            metadatas.append(

                {

                    "resume_name": resume["file_name"],

                    "candidate_name": profile.candidate_name,

                    "designation": profile.designation,

                    "candidate_type": profile.candidate_type,

                    "experience_years": str(
                        profile.experience_years
                    ),

                    "degree": profile.degree,

                    "university": profile.university,

                    "skills": ",".join(
                        profile.effective_skills
                    ),

                    "skill_count": str(
                        len(profile.effective_skills)
                    ),

                    "project_domains": ",".join(
                        profile.project_domains
                    ),

                    "certifications": ",".join(
                        profile.certifications
                    ),

                    "chunk_index": str(index),

                }

            )

            chunk_counter += 1

    vector_store.add(

        ids=ids,

        documents=documents,

        embeddings=embeddings,

        metadatas=metadatas,

    )

    print("\n")

    print("=" * 80)

    print("Resume Indexing Completed Successfully")

    print("=" * 80)

    print(f"Total Resumes Indexed : {len(resumes)}")

    print(f"Total Chunks Indexed : {len(ids)}")

    print("=" * 80)


if __name__ == "__main__":
    main()