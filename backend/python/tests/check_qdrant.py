from app.rag.vector_store import get_qdrant_client
from app.rag.collection_manager import COLLECTION_NAME

client = get_qdrant_client()

try:
    info = client.get_collection(COLLECTION_NAME)

    points, offset = client.scroll(
        collection_name=COLLECTION_NAME,
        limit=100,
        with_payload=True,
        with_vectors=False
    )

    print("Collection count:", info.points_count)
    print("Retrieved count:", len(points))
    print("Next offset:", offset)

    for point in points:
        print(
            point.id,
            "|",
            point.payload.get("section"),
            "|",
            point.payload.get("chunk_id")
        )

finally:
    client.close()