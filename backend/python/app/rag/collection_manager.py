
from qdrant_client import QdrantClient, models

COLLECTION_NAME = "pranav_knowledge"
VECTOR_SIZE = 384


def create_collection(client: QdrantClient) -> None:
    """
    Create the knowledge collection if it doesn't already exist.
    """

    if client.collection_exists(COLLECTION_NAME):
        print(f"Collection '{COLLECTION_NAME}' already exists.")
        return

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(
            size=VECTOR_SIZE,
            distance=models.Distance.COSINE
        )
    )

    print(f"Collection '{COLLECTION_NAME}' created successfully.")


def get_collection_info(client: QdrantClient):
    """
    Return collection information.
    """

    if not client.collection_exists(COLLECTION_NAME):
        return None

    return client.get_collection(COLLECTION_NAME)


def recreate_collection(client):
    if client.collection_exists(COLLECTION_NAME):
        client.delete(
            collection_name=COLLECTION_NAME,
            points_selector=models.FilterSelector(
                filter=models.Filter()
            )
        )
        print(f"All points deleted from '{COLLECTION_NAME}'.")

    else:
        create_collection(client)