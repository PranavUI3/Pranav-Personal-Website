
from pathlib import Path

from app.rag.pdf_loader import load_pdf
from app.rag.chunker import chunk_pages
from app.rag.document_metadata import extract_document_metadata


def ingest_pdf(file_path: str) -> dict:
    pdf_path = Path(file_path)

    # Step 1: Extract PDF text
    pages = load_pdf(str(pdf_path))

    # Step 2: Extract document metadata
    document_metadata = extract_document_metadata(
        str(pdf_path),
        pages
    )

    # Step 3: Split extracted text into chunks
    chunks = chunk_pages(
        pages=pages,
        document_name=document_metadata["document_name"]
    )

    # Step 4: Attach document metadata to every chunk
    for chunk in chunks:
        chunk["metadata"].update(document_metadata)

    return {
        "document_metadata": document_metadata,
        "total_pages": len(pages),
        "total_chunks": len(chunks),
        "chunks": chunks
    }
