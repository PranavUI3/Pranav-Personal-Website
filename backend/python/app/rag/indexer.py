from qdrant_client import QdrantClient, models
import uuid

from app.rag.embedding_service import generate_embeddings
from app.rag.collection_manager import COLLECTION_NAME


def index_chunks(
    client: QdrantClient,
    chunks: list[dict]
) -> int:

    if not chunks:
        return 0

    # Extract text from chunks
    texts = [chunk["text"] for chunk in chunks]

    # Generate vector embeddings
    embeddings = generate_embeddings(texts)

    # Prepare Qdrant points
    points = []

    for chunk, embedding in zip(chunks, embeddings):

        points.append(
            models.PointStruct(
                id=str(uuid.uuid5(uuid.NAMESPACE_DNS, chunk["chunk_id"])),
                vector=embedding,
                payload={
                    "text": chunk["text"],
                    **chunk["metadata"]
                }
            )
        )

    # Insert points into Qdrant
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    return len(points)