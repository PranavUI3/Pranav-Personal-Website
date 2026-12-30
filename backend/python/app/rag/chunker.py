
import tiktoken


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
        text = page["text"]

        tokens = tokenizer.encode(text)

        start = 0
        chunk_index = 1

        while start < len(tokens):
            end = min(start + chunk_size, len(tokens))

            chunk_tokens = tokens[start:end]
            chunk_text = tokenizer.decode(chunk_tokens).strip()

            if chunk_text:
                chunks.append({
                    "chunk_id": (
                        f"{document_name}-page-{page_number}"
                        f"-chunk-{chunk_index}"
                    ),
                    "text": chunk_text,
                    "metadata": {
                        "document_name": document_name,
                        "page_number": page_number,
                        "chunk_index": chunk_index,
                    }
                })

            if end == len(tokens):
                break

            start = end - overlap
            chunk_index += 1

    return chunks
