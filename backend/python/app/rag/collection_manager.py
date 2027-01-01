import psycopg

from app.rag.vector_store import ensure_vector_type, get_db_connection

SCHEMA_NAME = "rag"
TABLE_NAME = "knowledge_chunks"
FULL_TABLE_NAME = f"{SCHEMA_NAME}.{TABLE_NAME}"
VECTOR_SIZE = 384

CREATE_TABLE_SQL = f"""
CREATE EXTENSION IF NOT EXISTS vector;

CREATE SCHEMA IF NOT EXISTS {SCHEMA_NAME};

CREATE TABLE IF NOT EXISTS {FULL_TABLE_NAME} (
    id UUID PRIMARY KEY,
    chunk_id TEXT UNIQUE NOT NULL,
    text TEXT NOT NULL,
    section TEXT,
    document_name TEXT,
    page_number INTEGER,
    section_index INTEGER,
    chunk_index INTEGER,
    document_version TEXT,
    last_updated TEXT,
    source_type TEXT,
    content_hash TEXT,
    metadata JSONB,
    embedding vector({VECTOR_SIZE})
);
"""


def table_exists(conn: psycopg.Connection) -> bool:
    """
    Return True if rag.knowledge_chunks exists.
    """
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT EXISTS (
                SELECT 1
                FROM information_schema.tables
                WHERE table_schema = %s
                  AND table_name = %s
            );
            """,
            (SCHEMA_NAME, TABLE_NAME),
        )
        row = cur.fetchone()
        return bool(row and row[0])


def create_collection(conn: psycopg.Connection | None = None) -> None:
    """
    Ensure the pgvector extension, rag schema, and rag.knowledge_chunks table exist.
    """
    def _create(active_conn: psycopg.Connection) -> None:
        if table_exists(active_conn):
            ensure_vector_type(active_conn)
            print(f"Table '{FULL_TABLE_NAME}' already exists.")
            return

        with active_conn.cursor() as cur:
            cur.execute(CREATE_TABLE_SQL)

        ensure_vector_type(active_conn)
        print(f"Table '{FULL_TABLE_NAME}' created successfully.")

    if conn is not None:
        _create(conn)
        return

    with get_db_connection() as pooled_conn:
        _create(pooled_conn)


def get_collection_info(conn: psycopg.Connection | None = None) -> dict | None:
    """
    Return vector table metadata and row count, or None if the table does not exist.
    """
    def _info(active_conn: psycopg.Connection) -> dict | None:
        if not table_exists(active_conn):
            return None

        with active_conn.cursor() as cur:
            cur.execute(f"SELECT COUNT(*) FROM {FULL_TABLE_NAME};")
            row = cur.fetchone()
            count = int(row[0]) if row else 0

        return {
            "schema": SCHEMA_NAME,
            "table": TABLE_NAME,
            "full_table_name": FULL_TABLE_NAME,
            "vector_size": VECTOR_SIZE,
            "points_count": count,
        }

    if conn is not None:
        return _info(conn)

    with get_db_connection() as pooled_conn:
        return _info(pooled_conn)


def clear_collection(conn: psycopg.Connection | None = None) -> int:
    """
    Delete all rows from rag.knowledge_chunks without dropping the table.
    """
    def _clear(active_conn: psycopg.Connection) -> int:
        if not table_exists(active_conn):
            create_collection(active_conn)
            return 0

        with active_conn.cursor() as cur:
            cur.execute(f"DELETE FROM {FULL_TABLE_NAME};")
            return cur.rowcount or 0

    if conn is not None:
        return _clear(conn)

    with get_db_connection() as pooled_conn:
        return _clear(pooled_conn)


def recreate_collection(conn: psycopg.Connection | None = None) -> None:
    """
    Ensure the table exists and remove all existing chunks before re-indexing.
    """
    def _recreate(active_conn: psycopg.Connection) -> None:
        if table_exists(active_conn):
            deleted = clear_collection(active_conn)
            print(f"All rows ({deleted}) deleted from '{FULL_TABLE_NAME}'.")
        else:
            create_collection(active_conn)

    if conn is not None:
        _recreate(conn)
        return

    with get_db_connection() as pooled_conn:
        _recreate(pooled_conn)
