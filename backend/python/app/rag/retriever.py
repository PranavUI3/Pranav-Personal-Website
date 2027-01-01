import psycopg
from pgvector import Vector

from app.rag.collection_manager import FULL_TABLE_NAME, VECTOR_SIZE
from app.rag.embedding_service import generate_embeddings
from app.rag.vector_store import ensure_vector_type, get_db_connection

DEFAULT_MIN_SCORE = 0.45

# Project-aware metadata matchers avoid hardcoding brittle full PDF heading titles.
# Matching checks both `section` and `metadata->>'parent_section'` case-insensitively.
PROJECT_CONFIGS = [
    {
        "key": "pranav_ai",
        "keywords": ("pranav ai", "portfolio chatbot", "portfolio assistant"),
        "patterns": ("%pranav ai%",),
        "exclude_patterns": ("%grounding and answering rules%",),
        "min_score": DEFAULT_MIN_SCORE,
    },
    {
        "key": "inkloom_ai",
        "keywords": ("inkloom", "inkloom ai"),
        "patterns": ("%inkloom%",),
        "exclude_patterns": (),
        "min_score": DEFAULT_MIN_SCORE,
    },
    {
        "key": "terratrends",
        "keywords": ("terratrends", "terra trends"),
        "patterns": ("%terratrends%", "%terra trends%"),
        "exclude_patterns": (),
        "min_score": DEFAULT_MIN_SCORE,
    },
    {
        "key": "flyvora",
        "keywords": ("flyvora", "airfare price index"),
        "patterns": ("%flyvora%", "%airfare price index%"),
        "exclude_patterns": (),
        "min_score": 0.30,
    },
]

PROJECT_QUERY_SQL = f"""
SELECT
    id,
    text,
    metadata,
    1 - (embedding <=> %s::vector) AS score
FROM {FULL_TABLE_NAME}
WHERE (
    COALESCE(section, '') ILIKE ANY(%s)
    OR COALESCE(metadata->>'parent_section', '') ILIKE ANY(%s)
)
AND NOT (
    COALESCE(section, '') ILIKE ANY(%s)
)
ORDER BY embedding <=> %s::vector ASC
LIMIT %s;
"""

PROJECT_QUERY_NO_EXCLUDE_SQL = f"""
SELECT
    id,
    text,
    metadata,
    1 - (embedding <=> %s::vector) AS score
FROM {FULL_TABLE_NAME}
WHERE (
    COALESCE(section, '') ILIKE ANY(%s)
    OR COALESCE(metadata->>'parent_section', '') ILIKE ANY(%s)
)
ORDER BY embedding <=> %s::vector ASC
LIMIT %s;
"""

# Exclude cover-page metadata ('General') from unfiltered semantic queries so it
# does not displace factual profile, education, learning, or career sections.
GENERAL_QUERY_SQL = f"""
SELECT
    id,
    text,
    metadata,
    1 - (embedding <=> %s::vector) AS score
FROM {FULL_TABLE_NAME}
WHERE COALESCE(section, '') <> 'General'
ORDER BY embedding <=> %s::vector ASC
LIMIT %s;
"""


def detect_projects(question: str) -> list[dict]:
    """
    Return matching project retrieval configs for a question.
    """
    question_lower = question.lower()
    return [
        config
        for config in PROJECT_CONFIGS
        if any(keyword in question_lower for keyword in config["keywords"])
    ]


def detect_sections(question: str) -> list[str]:
    """
    Return canonical project keys matched in the question.
    """
    return [config["key"] for config in detect_projects(question)]


def _append_results(
    rows: list[tuple],
    min_score: float,
    seen_ids: set,
    target: list[dict],
) -> None:
    for point_id, text, metadata, score in rows:
        score_value = float(score)

        if score_value < min_score:
            continue

        if point_id in seen_ids:
            continue

        seen_ids.add(point_id)

        target.append({
            "text": text or "",
            "metadata": metadata if isinstance(metadata, dict) else {},
            "score": score_value,
        })


def retrieve_chunks(
    question: str,
    limit: int = 3,
    min_score: float = DEFAULT_MIN_SCORE,
    max_results: int | None = None,
    project_scoped: bool = True,
    conn: psycopg.Connection | None = None,
) -> list[dict]:
    """
    Retrieve relevant chunks from rag.knowledge_chunks using pgvector cosine distance.

    When a question references one or more known projects, retrieval scopes to each
    project's section and parent_section metadata using ILIKE patterns so subsection
    children (such as Flyvora's two implementations) remain included without leaking
    unrelated projects. Unfiltered queries exclude cover-page 'General' metadata.
    Combined results are deduplicated, ranked by similarity score descending, and
    capped by `max_results`.
    """
    if not question.strip():
        return []

    query_embedding = generate_embeddings([question])[0]

    if len(query_embedding) != VECTOR_SIZE:
        raise ValueError(
            f"Expected {VECTOR_SIZE}-dimensional query embedding, "
            f"got {len(query_embedding)}."
        )

    query_vector = Vector(query_embedding)
    matched_projects = detect_projects(question) if project_scoped else []

    if max_results is not None:
        effective_max_results = max_results
    elif matched_projects:
        effective_max_results = limit * len(matched_projects)
    else:
        effective_max_results = limit

    def _query(active_conn: psycopg.Connection) -> list[dict]:
        ensure_vector_type(active_conn)

        retrieved_chunks: list[dict] = []
        seen_ids: set = set()

        with active_conn.cursor() as cur:
            if matched_projects:
                for project in matched_projects:
                    patterns = list(project["patterns"])
                    exclude_patterns = list(project.get("exclude_patterns", ()))
                    effective_min_score = (
                        project["min_score"]
                        if min_score == DEFAULT_MIN_SCORE
                        else min_score
                    )

                    if exclude_patterns:
                        cur.execute(
                            PROJECT_QUERY_SQL,
                            (query_vector, patterns, patterns, exclude_patterns, query_vector, limit),
                        )
                    else:
                        cur.execute(
                            PROJECT_QUERY_NO_EXCLUDE_SQL,
                            (query_vector, patterns, patterns, query_vector, limit),
                        )
                    rows = cur.fetchall()
                    _append_results(rows, effective_min_score, seen_ids, retrieved_chunks)
            else:
                cur.execute(
                    GENERAL_QUERY_SQL,
                    (query_vector, query_vector, limit),
                )
                rows = cur.fetchall()
                _append_results(rows, min_score, seen_ids, retrieved_chunks)

        retrieved_chunks.sort(key=lambda item: item["score"], reverse=True)
        return retrieved_chunks[:effective_max_results]

    if conn is not None:
        return _query(conn)

    with get_db_connection() as pooled_conn:
        return _query(pooled_conn)
