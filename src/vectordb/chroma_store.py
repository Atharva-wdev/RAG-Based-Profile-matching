import chromadb

from config import (
    CHROMA_COLLECTION,
    CHROMA_DB_DIR,
)


class ChromaStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=str(CHROMA_DB_DIR)
        )

        self.collection = self.client.get_or_create_collection(
            name=CHROMA_COLLECTION,
            metadata={
                "hnsw:space": "cosine"
            },
        )

    def clear(self):

        try:
            self.client.delete_collection(
                CHROMA_COLLECTION
            )
        except Exception:
            pass

        self.collection = self.client.get_or_create_collection(
            name=CHROMA_COLLECTION,
            metadata={
                "hnsw:space": "cosine"
            },
        )

    def add(
        self,
        ids,
        documents,
        embeddings,
        metadatas,
    ):

        normalized_embeddings = []

        for embedding in embeddings:

            if hasattr(embedding, "tolist"):
                normalized_embeddings.append(
                    embedding.tolist()
                )
            else:
                normalized_embeddings.append(
                    embedding
                )

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=normalized_embeddings,
            metadatas=metadatas,
        )

    def search(
        self,
        embedding,
        top_k=5,
    ):

        if hasattr(embedding, "tolist"):
            embedding = embedding.tolist()

        return self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k,
        )