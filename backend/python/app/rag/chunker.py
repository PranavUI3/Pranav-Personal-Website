import re
import tiktoken

# Running headers/footers that should not create standalone chunks or break section flow.
NOISE_LINE_PATTERNS = [
    re.compile(
        r"^\s*Pranav Sharma\s*\|\s*Personal Knowledge Base\s+v\d+(?:\.\d+)*\s*$",
        re.IGNORECASE,
    ),
    re.compile(r"^\s*Page\s+\d+\s*$", re.IGNORECASE),
    re.compile(
        r"^\s*End of Knowledge Base\s*[—–-]\s*Version\s+\d+(?:\.\d+)*\s*$",
        re.IGNORECASE,
    ),
]

# Matches numbered major headings ("4. Projects"), subsections ("4.4 Flyvora — ..."),
# and nested numbered items ("1. Personal Node.js implementation").
NUMBERED_HEADING_PATTERN = re.compile(r"^\s*(\d+(?:\.\d+)*)\.?\s+(.+?)\s*$")
CONTINUED_SUFFIX_PATTERN = re.compile(r"\s*\(\s*continued\s*\)\s*$", re.IGNORECASE)

# Unnumbered project heading fallbacks for documents without section numbering.
UNNUMBERED_HEADING_PATTERNS = [
    re.compile(r"^\s*Pranav AI\s*[—–-].*$", re.IGNORECASE),
    re.compile(r"^\s*Inkloom AI\s*$", re.IGNORECASE),
    re.compile(r"^\s*TerraTrends\s*$", re.IGNORECASE),
    re.compile(r"^\s*Flyvora\s*/.*$", re.IGNORECASE),
]

MAX_HEADING_WORDS = 16


def _is_noise_line(line: str) -> bool:
    stripped = line.strip()
    return not stripped or any(pattern.match(stripped) for pattern in NOISE_LINE_PATTERNS)


def _parse_numbered_heading(stripped: str) -> tuple[tuple[int, ...], str, bool] | None:
    """
    Parse a numbered heading into (number_tuple, title_without_continued, is_continued).
    Returns None if the line does not look like a heading.
    """
    match = NUMBERED_HEADING_PATTERN.match(stripped)
    if not match:
        return None

    number_str, title = match.group(1), match.group(2).strip()
    is_continued = bool(CONTINUED_SUFFIX_PATTERN.search(title))
    clean_title = CONTINUED_SUFFIX_PATTERN.sub("", title).strip()

    if not clean_title:
        return None

    # Guard against numbered full sentences masquerading as headings.
    if not is_continued and (
        len(clean_title.split()) > MAX_HEADING_WORDS or clean_title.endswith(".")
    ):
        return None

    number_tuple = tuple(int(part) for part in number_str.split("."))
    return number_tuple, clean_title, is_continued


def _is_unnumbered_heading(stripped: str) -> bool:
    return any(pattern.match(stripped) for pattern in UNNUMBERED_HEADING_PATTERNS)


def parse_document_sections(pages: list[dict]) -> list[dict]:
    """
    Parse PDF pages into ordered logical sections while preserving parent hierarchy
    and merging content that continues across page boundaries.
    """
    sections: list[dict] = []

    last_major_number = 0
    major_section: str | None = None
    parent_section: str | None = None
    current_section = "General"
    current_lines: list[tuple[int, str]] = []

    def _flush() -> None:
        nonlocal current_lines
        content = "\n".join(line for _, line in current_lines).strip()
        if content:
            page_numbers = sorted({page_num for page_num, _ in current_lines})
            sections.append({
                "section": current_section,
                "parent_section": parent_section or current_section,
                "major_section": major_section,
                "text": content,
                "page_number": page_numbers[0],
                "page_numbers": page_numbers,
            })
        current_lines = []

    for page in pages:
        page_number = page["page_number"]

        for raw_line in page["text"].splitlines():
            stripped = raw_line.strip()

            if _is_noise_line(raw_line):
                continue

            numbered = _parse_numbered_heading(stripped)

            if numbered is not None:
                number_tuple, clean_title, is_continued = numbered

                # Page-continuation headers like "4. Projects (continued)" do not start a new section.
                if is_continued:
                    if len(number_tuple) == 1:
                        major_num = number_tuple[0]
                        if major_num >= last_major_number:
                            last_major_number = major_num
                            major_section = f"{major_num}. {clean_title}"
                    continue

                if len(number_tuple) == 1:
                    heading_num = number_tuple[0]

                    # Sequential top-level section (e.g. 1, 2, 3, 4, 5, ...).
                    if heading_num == last_major_number + 1:
                        _flush()
                        last_major_number = heading_num
                        major_section = stripped
                        parent_section = None
                        current_section = stripped
                        continue

                    # Nested numbered heading inside an active subsection (e.g. Flyvora 1. / 2.).
                    if parent_section is not None:
                        _flush()
                        current_section = stripped
                        continue

                    # Fallback for standalone non-sequential top-level headings.
                    if heading_num > last_major_number:
                        _flush()
                        last_major_number = heading_num
                        major_section = stripped
                        parent_section = None
                        current_section = stripped
                        continue

                else:
                    # Multi-level subsection heading (e.g. 4.1, 4.2, 4.3, 4.4).
                    _flush()
                    if number_tuple[0] > last_major_number:
                        last_major_number = number_tuple[0]
                    if len(number_tuple) == 2 or parent_section is None:
                        parent_section = stripped
                    current_section = stripped
                    continue

            if _is_unnumbered_heading(stripped):
                _flush()
                parent_section = stripped
                current_section = stripped
                continue

            current_lines.append((page_number, stripped))

    _flush()
    return sections


def split_sections(text: str) -> list[dict]:
    """
    Split a single block of text into sections using the hierarchical section parser.
    """
    return parse_document_sections([{"page_number": 1, "text": text}])


def _build_section_header(section: dict) -> str:
    """
    Build a concise heading prefix so embeddings and retrieved chunks retain parent context.
    """
    section_title = section["section"]
    parent_title = section.get("parent_section")

    if section_title == "General":
        return ""

    if parent_title and parent_title != section_title:
        return f"{parent_title}\n{section_title}"

    return section_title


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
    sections = parse_document_sections(pages)
    chunks: list[dict] = []

    for section_index, section in enumerate(sections, start=1):
        header = _build_section_header(section)
        header_prefix = f"{header}\n" if header else ""
        header_tokens = tokenizer.encode(header_prefix) if header_prefix else []

        body_chunk_size = chunk_size - len(header_tokens)
        if body_chunk_size <= overlap:
            raise ValueError(
                f"Section header for '{section['section']}' is too long for "
                f"chunk_size={chunk_size} and overlap={overlap}."
            )

        body_tokens = tokenizer.encode(section["text"])
        if not body_tokens:
            continue

        start = 0
        chunk_index = 1
        page_number = section["page_number"]
        page_numbers = section["page_numbers"]

        while start < len(body_tokens):
            end = min(start + body_chunk_size, len(body_tokens))
            body_text = tokenizer.decode(body_tokens[start:end]).strip()

            if body_text:
                chunk_text = f"{header_prefix}{body_text}" if header_prefix else body_text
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
                        "page_numbers": page_numbers,
                        "section": section["section"],
                        "parent_section": section["parent_section"],
                        "major_section": section["major_section"],
                        "section_index": section_index,
                        "chunk_index": chunk_index,
                    },
                })

            if end == len(body_tokens):
                break

            start = end - overlap
            chunk_index += 1

    return chunks
