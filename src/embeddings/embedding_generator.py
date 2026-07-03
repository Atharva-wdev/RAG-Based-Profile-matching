from sentence_transformers import SentenceTransformer


class EmbeddingGenerator:

    def __init__(
        self,
        model_name: str,
    ):

        self.model = SentenceTransformer(
            model_name
        )

    def generate(
        self,
        texts: list[str],
    ):

        return self.model.encode(

            texts,

            convert_to_numpy=True,

            normalize_embeddings=True,
        )