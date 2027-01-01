import uuid

import psycopg
from pgvector import Vector
from psycopg.types.json import Jsonb

from app.rag.collection_manager import FULL_TABLE_NAME, VECTOR_SIZE
from app.rag.embedding_service import generate_embeddings
from app.rag.vector_store import ensure_vector_type, get_db_connection

UPSERT_SQL = f"""
INSERT INTO {FULL_TABLE_NAME} (
    id,
    chunk_id,
    text,
    section,
    document_name,
    page_number,
    section_index,
    chunk_index,
    document_version,
    last_updated,
    source_type,
    content_hash,
    metadata,
    embedding
)
VALUES (
    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
)
ON CONFLICT (chunk_id) DO UPDATE SET
    id = EXCLUDED.id,
    text = EXCLUDED.text,
    section = EXCLUDED.section,
    document_name = EXCLUDED.document_name,
    page_number = EXCLUDED.page_number,
    section_index = EXCLUDED.section_index,
    chunk_index = EXCLUDED.chunk_index,
    document_version = EXCLUDED.document_version,
    last_updated = EXCLUDED.last_updated,
    source_type = EXCLUDED.source_type,
    content_hash = EXCLUDED.content_hash,
    metadata = EXCLUDED.metadata,
    embedding = EXCLUDED.embedding;
"""


def index_chunks(
    chunks: list[dict],
    conn: psycopg.Connection | None = None,
) -> int:
    if not chunks:
        return 0

    texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(texts)

    rows = []

    for chunk, embedding in zip(chunks, embeddings):
        if len(embedding) != VECTOR_SIZE:
            raise ValueError(
                f"Expected {VECTOR_SIZE}-dimensional embedding, got {len(embedding)}."
            )

        chunk_id = chunk["chunk_id"]
        metadata = chunk.get("metadata", {})
        point_id = uuid.uuid5(uuid.NAMESPACE_DNS, chunk_id)

        rows.append(
            (
                point_id,
                chunk_id,
                chunk["text"],
                metadata.get("section"),
                metadata.get("document_name"),
                metadata.get("page_number"),
                metadata.get("section_index"),
                metadata.get("chunk_index"),
                metadata.get("document_version"),
                metadata.get("last_updated"),
                metadata.get("source_type"),
                metadata.get("content_hash"),
                Jsonb(metadata),
                Vector(embedding),
            )
        )

    def _upsert(active_conn: psycopg.Connection) -> int:
        ensure_vector_type(active_conn)
        with active_conn.cursor() as cur:
            cur.executemany(UPSERT_SQL, rows)
        return len(rows)

    if conn is not None:
        return _upsert(conn)

    with get_db_connection() as pooled_conn:
        return _upsert(pooled_conn)
