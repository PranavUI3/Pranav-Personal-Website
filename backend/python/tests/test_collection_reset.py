from app.rag.vector_store import get_qdrant_client
from app.rag.collection_manager import create_collection, COLLECTION_NAME

# 1. Delete collection
client = get_qdrant_client()

if client.collection_exists(COLLECTION_NAME):
    client.delete_collection(COLLECTION_NAME)

print("After deletion:", client.collection_exists(COLLECTION_NAME))
client.close()

# 2. Reopen storage and create collection
client = get_qdrant_client()
create_collection(client)
client.close()

# 3. Reopen again and verify
client = get_qdrant_client()

try:
    print("After reopening:", client.collection_exists(COLLECTION_NAME))

    info = client.get_collection(COLLECTION_NAME)
    print("Points after reopening:", info.points_count)
finally:
    client.close()