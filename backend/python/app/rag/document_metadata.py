
import hashlib
import re
from pathlib import Path


def extract_document_metadata(file_path: str, pages: list[dict]) -> dict:
    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if not pages:
        raise ValueError("No pages available to extract metadata.")

    first_page_text = pages[0]["text"]

    # Extract document version
    version_match = re.search(
        r"\bVersion\s+([0-9]+(?:\.[0-9]+)*)",
        first_page_text,
        re.IGNORECASE
    )

    # Extract last updated date
    date_match = re.search(
        r"\bUpdated\s+([^\n·]+)",
        first_page_text,
        re.IGNORECASE
    )

    # Calculate SHA-256 content hash
    file_hash = hashlib.sha256(
        pdf_path.read_bytes()
    ).hexdigest()

    return {
        "document_name": pdf_path.stem,
        "document_version": (
            version_match.group(1) if version_match else "unknown"
        ),
        "last_updated": (
            date_match.group(1).strip() if date_match else "unknown"
        ),
        "source_type": "pdf",
        "content_hash": file_hash
    }
