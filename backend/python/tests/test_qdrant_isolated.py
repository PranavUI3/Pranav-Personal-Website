"""
Non-destructive connectivity and pgvector extension check (replaces the old isolated Qdrant test).
"""

from app.rag.collection_manager import FULL_TABLE_NAME, get_collection_info
from app.rag.vector_store import close_connection_pool, get_db_connection


def main():
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT current_database(), version();")
                db_name, pg_version = cur.fetchone()
                print("Database:", db_name)
                print("PostgreSQL:", pg_version)

                cur.execute(
                    "SELECT extversion FROM pg_extension WHERE extname = 'vector';"
                )
                ext_row = cur.fetchone()
                print("pgvector extension:", ext_row[0] if ext_row else "NOT INSTALLED")

                cur.execute(
                    """
                    SELECT EXISTS (
                        SELECT 1
                        FROM information_schema.schemata
                        WHERE schema_name = 'rag'
                    );
                    """
                )
                rag_exists = cur.fetchone()[0]
                print("rag schema exists:", rag_exists)

        info = get_collection_info()
        if info:
            print(f"{FULL_TABLE_NAME} row count:", info["points_count"])
        else:
            print(f"{FULL_TABLE_NAME} does not exist yet.")
    finally:
        close_connection_pool()


if __name__ == "__main__":
    main()
