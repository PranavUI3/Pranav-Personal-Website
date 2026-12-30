from pathlib import Path

from app.rag.ingestion import ingest_pdf
from app.rag.vector_store import get_qdrant_client
from app.rag.collection_manager import create_collection
from app.rag.indexer import index_chunks


BASE_DIR = Path(__file__).resolve().parents[1]

PDF_PATH = BASE_DIR / "knowledge_base" / "Pranav-Knowledge-Base.pdf"


# Step 1: Process PDF
result = ingest_pdf(str(PDF_PATH))

# Step 2: Connect to Qdrant
client = get_qdrant_client()

try:
    # Step 3: Ensure collection exists
    create_collection(client)

    # Step 4: Index PDF chunks
    indexed_count = index_chunks(
        client=client,
        chunks=result["chunks"]
    )

    print("\nINDEXING SUCCESSFUL")
    print("Document version:", result["document_metadata"]["document_version"])
    print("Total chunks:", result["total_chunks"])
    print("Indexed points:", indexed_count)

    # Step 5: Verify stored points
    info = client.get_collection("pranav_knowledge")

    print("Qdrant points count:", info.points_count)

finally:
    client.close()