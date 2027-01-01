from app.rag.collection_manager import FULL_TABLE_NAME, get_collection_info
from app.rag.vector_store import close_connection_pool, get_db_connection


def main():
    try:
        info = get_collection_info()

        if info is None:
            print(f"Table '{FULL_TABLE_NAME}' does not exist.")
            return

        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    f"""
                    SELECT id, section, chunk_id, page_number
                    FROM {FULL_TABLE_NAME}
                    ORDER BY page_number ASC, section_index ASC, chunk_index ASC
                    LIMIT 100;
                    """
                )
                rows = cur.fetchall()

        print("Table:", info["full_table_name"])
        print("Vector dimensions:", info["vector_size"])
        print("Row count:", info["points_count"])
        print("Retrieved count:", len(rows))

        for point_id, section, chunk_id, page_number in rows:
            print(
                point_id,
                "|",
                section,
                "|",
                chunk_id,
                "| Page:",
                page_number,
            )

    finally:
        close_connection_pool()


if __name__ == "__main__":
    main()
