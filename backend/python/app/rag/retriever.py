
import psycopg
from pgvector import Vector

from app.rag.collection_manager import FULL_TABLE_NAME, VECTOR_SIZE
from app.rag.embedding_service import generate_embeddings
from app.rag.vector_store import ensure_vector_type, get_db_connection

SECTION_QUERY_SQL = f"""
SELECT
    id,
    text,
    metadata,
    1 - (embedding <=> %s::vector) AS score
FROM {FULL_TABLE_NAME}
WHERE section = %s
ORDER BY embedding <=> %s::vector ASC
LIMIT %s;
"""

GENERAL_QUERY_SQL = f"""
SELECT
    id,
    text,
    metadata,
    1 - (embedding <=> %s::vector) AS score
FROM {FULL_TABLE_NAME}
ORDER BY embedding <=> %s::vector ASC
LIMIT %s;
"""


def detect_sections(question: str) -> list[str]:
    question_lower = question.lower()

    section_keywords = {
        "4. Projects": [
            "pranav ai",
            "portfolio chatbot",
            "portfolio assistant",
        ],
        "4.2 Inkloom AI — CodeNexus 2026 Team Project": [
            "inkloom",
        ],
        "4.3 TerraTrends — Earth and Climate Analytics": [
            "terratrends",
            "terra trends",
        ],
        "4.4 Flyvora — Airfare Price Index": [
            "flyvora",
            "airfare price index",
        ],
        "1. Personal Node.js implementation": [
            "flyvora",
            "airfare price index",
        ],
        "2. Collaborative Python implementation": [
            "flyvora",
            "airfare price index",
        ],
    }

    matched_sections = []

    for section, keywords in section_keywords.items():
        if any(keyword in question_lower for keyword in keywords):
            matched_sections.append(section)

    return matched_sections


def retrieve_chunks(
    question: str,
    limit: int = 3,
    min_score: float = 0.45,
    conn: psycopg.Connection | None = None,
) -> list[dict]:

    if not question.strip():
        return []

    query_embedding = generate_embeddings([question])[0]

    if len(query_embedding) != VECTOR_SIZE:
        raise ValueError(
            f"Expected {VECTOR_SIZE}-dimensional query embedding, "
            f"got {len(query_embedding)}."
        )

    query_vector = Vector(query_embedding)
    target_sections = detect_sections(question)

    def _query(active_conn: psycopg.Connection) -> list[dict]:
        ensure_vector_type(active_conn)

        retrieved_chunks = []
        seen_ids = set()

        with active_conn.cursor() as cur:

            if target_sections:
                for section in target_sections:

                    section_min_score = min_score

                    # Apply a lower threshold to Flyvora-related questions.
                    if any(
                        keyword in question.lower()
                        for keyword in ["flyvora", "airfare price index"]
                    ):
                        section_min_score = 0.30

                    cur.execute(
                        SECTION_QUERY_SQL,
                        (query_vector, section, query_vector, limit),
                    )

                    rows = cur.fetchall()

                    for point_id, text, metadata, score in rows:
                        score_value = float(score)

                        if score_value < section_min_score:
                            continue

                        if point_id in seen_ids:
                            continue

                        seen_ids.add(point_id)

                        retrieved_chunks.append({
                            "text": text or "",
                            "metadata": (
                                metadata if isinstance(metadata, dict) else {}
                            ),
                            "score": score_value,
                        })

            else:
                cur.execute(
                    GENERAL_QUERY_SQL,
                    (query_vector, query_vector, limit),
                )

                rows = cur.fetchall()

                for point_id, text, metadata, score in rows:
                    score_value = float(score)

                    if score_value < min_score:
                        continue

                    if point_id in seen_ids:
                        continue

                    seen_ids.add(point_id)

                    retrieved_chunks.append({
                        "text": text or "",
                        "metadata": (
                            metadata if isinstance(metadata, dict) else {}
                        ),
                        "score": score_value,
                    })

        return retrieved_chunks

    if conn is not None:
        return _query(conn)

    with get_db_connection() as pooled_conn:
        return _query(pooled_conn)
