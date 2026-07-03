# 🚀 RAG-Based Profile Matching System

An AI-powered Resume Matching System that uses **Retrieval Augmented Generation (RAG)** principles to semantically match resumes against a Job Description (JD).

The system parses resumes, extracts structured metadata, creates vector embeddings, indexes them in **ChromaDB**, performs semantic search, and ranks candidates using a hybrid scoring algorithm.

---

# ✨ Features

- 📄 Resume Parsing (PDF)
- 🧠 Metadata Extraction
- 🔍 Semantic Resume Search
- 🧩 Resume Chunking
- 📚 ChromaDB Vector Database
- 🤖 Sentence Transformer Embeddings
- 💼 Job Description Parsing
- 📊 Hybrid Candidate Ranking
- 📁 JSON Result Export
- 🧱 Modular & Extensible Architecture

---

# 🏗️ System Architecture

```
                    +-----------------------+
                    |   Resume PDFs (.pdf)  |
                    +-----------+-----------+
                                |
                                v
                     +----------------------+
                     |   Resume Loader      |
                     +----------------------+
                                |
                                v
                     +----------------------+
                     |   Resume Parser      |
                     +----------------------+
                                |
                                v
                 +-----------------------------+
                 | Candidate Metadata Builder  |
                 +-----------------------------+
                                |
                                v
                     +----------------------+
                     | Resume Chunker       |
                     +----------------------+
                                |
                                v
                 +-----------------------------+
                 | Sentence Transformer        |
                 | Embedding Generator         |
                 +-----------------------------+
                                |
                                v
                     +----------------------+
                     | ChromaDB             |
                     | Vector Database      |
                     +----------------------+
                                |
                                |
          Job Description       |
                |               |
                v               |
     +---------------------+    |
     | JD Parser           |    |
     +---------------------+    |
                |               |
                +---------------+
                                |
                                v
                   +------------------------+
                   | Semantic Search        |
                   +------------------------+
                                |
                                v
                   +------------------------+
                   | Hybrid Ranker          |
                   +------------------------+
                                |
                                v
                  ranked_candidates.json
```

---

# 📂 Project Structure

```
RAG-Based-Profile-Matching
│
├── chroma_db/
│
├── data/
│   ├── resumes/
│   └── job_descriptions/
│
├── output/
│
├── src/
│   ├── chunking/
│   ├── embeddings/
│   ├── jd/
│   ├── knowledge/
│   ├── loaders/
│   ├── matcher/
│   ├── metadata/
│   ├── parser/
│   ├── ranking/
│   ├── retrieval/
│   ├── vectordb/
│   │
│   ├── config.py
│   ├── resume_rag.py
│   └── job_matcher.py
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Technology Stack

### Programming Language

- Python 3.12+

### AI / NLP

- Sentence Transformers
- all-MiniLM-L6-v2

### Vector Database

- ChromaDB

### Resume Parsing

- PyMuPDF

### Chunking

- LangChain Text Splitters

### Data Processing

- NumPy

---

# 📦 Installation

Clone the repository

```bash
git clone <repository-url>

cd RAG-Based-Profile-Matching
```

Create Virtual Environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Linux / Mac

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 📁 Input Folder Structure

Place resumes inside

```
data/resumes/
```

Example

```
resume1.pdf
resume2.pdf
resume3.pdf
```

Place Job Description inside

```
data/job_descriptions/jd.txt
```

---

# ▶️ Running the Project

## Step 1

Index resumes

```bash
python src/resume_rag.py
```

Output

```
Resume Indexing Started

Processing Resume1.pdf

Chunks Created : 10

Resume Indexing Completed Successfully
```

---

## Step 2

Run Matching

```bash
python src/job_matcher.py
```

Output

```
TOP MATCHED CANDIDATES

Rank #1

Candidate : John Doe

Score : 92.4
```

---

# 📄 Output

Results are exported to

```
output/ranked_candidates.json
```

Example

```json
[
  {
    "rank": 1,
    "candidate_name": "John Doe",
    "overall_score": 92.3,
    "matched_skills": [
      "Java",
      "Spring Boot",
      "Docker"
    ],
    "missing_skills": [
      "Kafka"
    ]
  }
]
```

---

# 🧠 Matching Strategy

Candidate score is computed using a hybrid ranking model.

| Component | Weight |
|-----------|--------|
| Semantic Similarity | 40% |
| Skill Match | 35% |
| Experience | 15% |
| Education | 5% |
| Certifications | 5% |

---

# 📌 Design Decisions

- Rule-based Resume Parser
- Resume Chunking before Embedding
- ChromaDB as Vector Store
- Sentence Transformer Embeddings
- Hybrid Ranking instead of pure semantic similarity
- Modular Architecture with Separation of Concerns

---

# ⚠️ Assumptions

- Resumes are provided in PDF format.
- Job Description is available as plain text.
- Resume layouts follow common professional formats.
- English language resumes only.

---

# 🚧 Limitations

- Rule-based parsing may not perfectly handle highly complex resume layouts.
- Multi-column PDFs may reduce extraction accuracy depending on PDF formatting.
- Experience extraction relies on explicit year mentions or date ranges.
- Current implementation supports one Job Description at a time.

---

# 🔮 Future Improvements

- LLM-based Resume Parser
- OCR Support for Scanned PDFs
- Support DOCX Resumes
- Streamlit Web Interface
- REST API using FastAPI
- Multiple Embedding Models
- Cross Encoder Re-ranking
- Redis Caching
- Metadata Filtering in ChromaDB
- Batch Job Description Processing

---

# 📈 Possible Enhancements

- Explainable AI Candidate Matching
- Skill Gap Analysis
- Resume Recommendations
- Interview Question Generator
- Candidate Summary using LLM
- Recruiter Dashboard

---

# 👨‍💻 Author

Developed as part of a **RAG-Based Profile Matching Assignment** to demonstrate:

- Retrieval Augmented Generation (RAG)
- Vector Databases
- Semantic Search
- Resume Parsing
- Information Retrieval
- AI-assisted Candidate Ranking

---

# 📜 License

This project is intended for educational and assignment purposes.