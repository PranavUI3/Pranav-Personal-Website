
from pathlib import Path
from qdrant_client import QdrantClient


# Project root: backend/python/
BASE_DIR = Path(__file__).resolve().parents[2]

# Persistent local database directory
QDRANT_STORAGE_PATH = BASE_DIR / "storage" / "qdrant"


def get_qdrant_client() -> QdrantClient:
    """
    Create a persistent local Qdrant client.
    """

    QDRANT_STORAGE_PATH.mkdir(
        parents=True,
        exist_ok=True
    )

    client = QdrantClient(
        path=str(QDRANT_STORAGE_PATH)
    )

    return client
