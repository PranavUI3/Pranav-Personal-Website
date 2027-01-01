from pathlib import Path

from app.rag.collection_manager import (
    FULL_TABLE_NAME,
    get_collection_info,
    recreate_collection,
)
from app.rag.indexer import index_chunks
from app.rag.ingestion import ingest_pdf
from app.rag.vector_store import close_connection_pool, get_db_connection

BASE_DIR = Path(__file__).resolve().parents[1]
PDF_PATH = BASE_DIR / "knowledge_base" / "Pranav-Knowledge-Base.pdf"


def main():
    # Step 1: Process PDF
    result = ingest_pdf(str(PDF_PATH))

    try:
        # Step 2: Ensure rag.knowledge_chunks exists and clear previous rows
        recreate_collection()

        info = get_collection_info()
        print(
            "\nRows immediately after reset:",
            info["points_count"] if info else 0,
        )

        # Step 3: Index new chunks into PostgreSQL with pgvector
        indexed_count = index_chunks(chunks=result["chunks"])

        print("\nINDEXING RESULT")
        print("Document version:", result["document_metadata"]["document_version"])
        print("Total chunks:", result["total_chunks"])
        print("Indexed rows:", indexed_count)

        # Step 4: Verify final table state
        info = get_collection_info()

        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    f"""
                    SELECT id, section, page_number, chunk_id
                    FROM {FULL_TABLE_NAME}
                    ORDER BY page_number ASC, section_index ASC, chunk_index ASC
                    LIMIT 100;
                    """
                )
                rows = cur.fetchall()

        print("\nFINAL VERIFICATION")
        print("PostgreSQL row count:", info["points_count"] if info else 0)
        print("Retrieved rows:", len(rows))

        for point_id, section, page_number, chunk_id in rows:
            print(
                point_id,
                "| Section:",
                section,
                "| Page:",
                page_number,
                "| Chunk ID:",
                chunk_id,
            )

    finally:
        close_connection_pool()


if __name__ == "__main__":
    main()
