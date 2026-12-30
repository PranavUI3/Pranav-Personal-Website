import shutil
from pathlib import Path
from qdrant_client import QdrantClient, models

TEST_PATH = Path("storage/qdrant_isolated")
COLLECTION_NAME = "test_collection"

# Clean isolated test storage
shutil.rmtree(TEST_PATH, ignore_errors=True)

client = QdrantClient(path=str(TEST_PATH))

try:
    # Create collection
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(
            size=4,
            distance=models.Distance.COSINE
        )
    )

    # Insert test point
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            models.PointStruct(
                id=1,
                vector=[0.1, 0.2, 0.3, 0.4],
                payload={"test": "data"}
            )
        ]
    )

    print(
        "Before clearing:",
        client.get_collection(COLLECTION_NAME).points_count
    )

    # Delete all points without deleting the collection
    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=models.FilterSelector(
            filter=models.Filter()
        )
    )

    print(
        "After clearing:",
        client.get_collection(COLLECTION_NAME).points_count
    )

finally:
    client.close()

# Reopen and verify persistence
client = QdrantClient(path=str(TEST_PATH))

try:
    print(
        "After reopening:",
        client.get_collection(COLLECTION_NAME).points_count
    )

finally:
    client.close()