
from fastembed import TextEmbedding
from math import sqrt

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# Load the model once and reuse it
_embedding_model = None


def get_embedding_model() -> TextEmbedding:
    global _embedding_model

    if _embedding_model is None:
        _embedding_model = TextEmbedding(
            model_name=MODEL_NAME,
            threads=1
        )

    return _embedding_model


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []

    model = get_embedding_model()

    embeddings = model.embed(texts)

    normalized_embeddings = []

    for embedding in embeddings:
        vector = embedding.tolist()

        # Preserve the previous normalize_embeddings=True behavior
        norm = sqrt(sum(value * value for value in vector))

        if norm:
            vector = [value / norm for value in vector]

        normalized_embeddings.append(vector)

    return normalized_embeddings
