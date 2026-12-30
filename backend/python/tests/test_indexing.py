
from pathlib import Path

from app.rag.ingestion import ingest_pdf
from app.rag.vector_store import get_qdrant_client
from app.rag.collection_manager import (
    recreate_collection,
    COLLECTION_NAME,
)
from app.rag.indexer import index_chunks


BASE_DIR = Path(__file__).resolve().parents[1]
PDF_PATH = BASE_DIR / "knowledge_base" / "Pranav-Knowledge-Base.pdf"


def main():
    # Step 1: Process PDF
    result = ingest_pdf(str(PDF_PATH))

    # Step 2: Connect to Qdrant
    client = get_qdrant_client()

    try:
        # Step 3: Recreate collection
        recreate_collection(client)

        info = client.get_collection(COLLECTION_NAME)
        print(
            "\nPoints immediately after recreation:",
            info.points_count
        )

        # Step 4: Index new chunks
        indexed_count = index_chunks(
            client=client,
            chunks=result["chunks"]
        )

        print("\nINDEXING RESULT")
        print("Document version:", result["document_metadata"]["document_version"])
        print("Total chunks:", result["total_chunks"])
        print("Indexed points:", indexed_count)

        # Step 5: Verify final collection
        info = client.get_collection(COLLECTION_NAME)

        points, _ = client.scroll(
            collection_name=COLLECTION_NAME,
            limit=100,
            with_payload=True,
            with_vectors=False
        )

        print("\nFINAL VERIFICATION")
        print("Qdrant points count:", info.points_count)
        print("Retrieved points:", len(points))

        for point in points:
            print(
                point.id,
                "| Section:", point.payload.get("section"),
                "| Page:", point.payload.get("page_number")
            )

    finally:
        client.close()


if __name__ == "__main__":
    main()
