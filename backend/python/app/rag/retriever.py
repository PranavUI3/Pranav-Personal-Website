from qdrant_client import QdrantClient, models

from app.rag.embedding_service import generate_embeddings
from app.rag.collection_manager import COLLECTION_NAME


def retrieve_chunks(
    client: QdrantClient,
    question: str,
    limit: int = 3,
    min_score: float = 0.45
) -> list[dict]:

    if not question.strip():
        return []

    # Convert visitor's question into an embedding
    query_embedding = generate_embeddings([question])[0]

    # Search Qdrant for similar vectors
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding,
        limit=limit,
        with_payload=True
    )

    retrieved_chunks = []

    for point in results.points:
        if point.score < min_score:
            continue
        retrieved_chunks.append({
            "text": point.payload.get("text", ""),
            "metadata": {
                key: value
                for key, value in point.payload.items()
                if key != "text"
            },
            "score": point.score
        })

    return retrieved_chunks