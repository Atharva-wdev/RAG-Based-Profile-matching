from embeddings.embedding_generator import EmbeddingGenerator

from config import EMBEDDING_MODEL


class SemanticSearch:

    def __init__(

        self,

        vector_store,

    ):

        self.vector_store = vector_store

        self.embedding_model = EmbeddingGenerator(
            EMBEDDING_MODEL
        )

    def search(

        self,

        query,

        top_k=5,

    ):

        embedding = self.embedding_model.generate(
            [query]
        )[0]

        return self.vector_store.search(

            embedding,

            top_k,

        )