import re
import tiktoken

# Recognize major sections and individual project headings.
SECTION_PATTERNS = [
    r"^\s*\d+(?:\.\d+)*\.?\s+.+$",
    r"^\s*Pranav AI\s*[—–-].*$",
    r"^\s*Inkloom AI\s*$",
    r"^\s*TerraTrends\s*$",
    r"^\s*Flyvora\s*/.*$",
]

def split_sections(text: str) -> list[dict]:
    lines = text.splitlines()
    sections = []
    current_title = "General"
    current_lines = []

    patterns = [re.compile(p, re.IGNORECASE) for p in SECTION_PATTERNS]

    for line in lines:
        stripped = line.strip()

        is_heading = (
            stripped
            and any(pattern.match(stripped) for pattern in patterns)
        )

        if is_heading:
            content = "\n".join(current_lines).strip()

            if content:
                sections.append({
                    "section": current_title,
                    "text": content,
                })

            current_title = stripped
            current_lines = []
        else:
            current_lines.append(line)

    content = "\n".join(current_lines).strip()

    if content:
        sections.append({
            "section": current_title,
            "text": content,
        })

    return sections

def chunk_pages(
    pages: list[dict],
    document_name: str,
    chunk_size: int = 500,
    overlap: int = 75,
) -> list[dict]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be between zero and chunk size.")

    tokenizer = tiktoken.get_encoding("cl100k_base")
    chunks = []

    for page in pages:
        page_number = page["page_number"]
        sections = split_sections(page["text"])

        for section_index, section in enumerate(sections, start=1):
            tokens = tokenizer.encode(section["text"])

            start = 0
            chunk_index = 1

            while start < len(tokens):
                end = min(start + chunk_size, len(tokens))
                chunk_text = tokenizer.decode(
                    tokens[start:end]
                ).strip()

                if chunk_text:
                    chunks.append({
                        "chunk_id": (
                            f"{document_name}-page-{page_number}"
                            f"-section-{section_index}"
                            f"-chunk-{chunk_index}"
                        ),
                        "text": chunk_text,
                        "metadata": {
                            "document_name": document_name,
                            "page_number": page_number,
                            "section": section["section"],
                            "section_index": section_index,
                            "chunk_index": chunk_index,
                        },
                    })

                if end == len(tokens):
                    break

                start = end - overlap
                chunk_index += 1

    return chunks
