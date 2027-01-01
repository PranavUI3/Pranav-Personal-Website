from app.rag.collection_manager import (
    FULL_TABLE_NAME,
    clear_collection,
    create_collection,
    get_collection_info,
)
from app.rag.vector_store import close_connection_pool


def main():
    try:
        # 1. Ensure extension, rag schema, and knowledge_chunks table exist
        create_collection()
        before = get_collection_info()
        print("Before clearing:", before["points_count"] if before else 0)

        # 2. Clear all rows without dropping the table
        deleted = clear_collection()
        print(f"Deleted rows from '{FULL_TABLE_NAME}':", deleted)

        # 3. Verify table persists and is empty
        after = get_collection_info()
        print("After clearing:", after["points_count"] if after else None)
    finally:
        close_connection_pool()


if __name__ == "__main__":
    main()
