from langchain_text_splitters import RecursiveCharacterTextSplitter


class ResumeChunker:

    def __init__(
        self,
        chunk_size: int = 500,
        chunk_overlap: int = 100,
    ):

        self.splitter = RecursiveCharacterTextSplitter(

            chunk_size=chunk_size,

            chunk_overlap=chunk_overlap,

            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                "",
            ],
        )

    def chunk(self, text: str) -> list[str]:

        if not text:
            return []

        chunks = self.splitter.split_text(text)

        return [chunk.strip() for chunk in chunks if chunk.strip()]