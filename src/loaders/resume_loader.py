from pathlib import Path

import fitz


class ResumeLoader:
    """
    Loads resumes from a directory.

    Returns:
        [
            {
                "file_name": "...",
                "file_path": "...",
                "text": "...",
            }
        ]
    """

    def __init__(self, resume_directory: Path):
        self.resume_directory = Path(resume_directory)

    def load(self) -> list[dict]:
        resumes = []

        if not self.resume_directory.exists():
            raise FileNotFoundError(
                f"Resume directory not found: {self.resume_directory}"
            )

        pdf_files = sorted(self.resume_directory.glob("*.pdf"))

        for pdf in pdf_files:

            try:

                text = self._extract_text(pdf)

                if text.strip():

                    resumes.append(
                        {
                            "file_name": pdf.name,
                            "file_path": str(pdf.resolve()),
                            "text": text,
                        }
                    )

            except Exception as e:
                print(f"Error while reading {pdf}")
                print(type(e).__name__, e)
                print(e)

        return resumes

    @staticmethod
    def _extract_text(pdf_path: Path) -> str:

        document = fitz.open(pdf_path)

        pages = []

        for page in document:
            pages.append(page.get_text())

        document.close()

        return "\n".join(pages)