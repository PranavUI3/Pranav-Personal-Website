import os
import threading
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import psycopg
from dotenv import load_dotenv
from pgvector.psycopg import register_vector
from psycopg_pool import ConnectionPool

# Project root: backend/python/
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

_pool: ConnectionPool | None = None
_pool_lock = threading.Lock()


def _normalize_database_url(url: str) -> str:
    """
    Strip Prisma-only URI query parameters (such as ?schema=public) that libpq/psycopg reject.
    """
    parts = urlsplit(url)
    if not parts.query:
        return url

    filtered_params = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if key.lower() != "schema"
    ]
    return urlunsplit(
        (parts.scheme, parts.netloc, parts.path, urlencode(filtered_params), parts.fragment)
    )


def get_database_url() -> str:
    raw_url = os.getenv("DATABASE_URL")

    if not raw_url:
        raise ValueError("DATABASE_URL is missing from backend/python/.env")

    return _normalize_database_url(raw_url)


def _configure_connection(conn: psycopg.Connection) -> None:
    """
    Register the pgvector adapter on newly opened pooled connections when the extension exists.
    """
    try:
        register_vector(conn)
        conn.commit()
    except psycopg.ProgrammingError:
        # The vector extension may not have been created yet (e.g. before initial schema setup).
        conn.rollback()


def ensure_vector_type(conn: psycopg.Connection) -> None:
    """
    Ensure the pgvector type adapter is registered on the given connection.
    """
    try:
        register_vector(conn)
    except psycopg.ProgrammingError as error:
        raise RuntimeError(
            "pgvector extension is not installed in the database. "
            "Run 'CREATE EXTENSION IF NOT EXISTS vector;' on pranav_ai."
        ) from error


def get_connection_pool() -> ConnectionPool:
    """
    Lazily initialize and return the shared psycopg3 connection pool.
    """
    global _pool

    if _pool is None:
        with _pool_lock:
            if _pool is None:
                _pool = ConnectionPool(
                    conninfo=get_database_url(),
                    min_size=1,
                    max_size=10,
                    open=True,
                    configure=_configure_connection,
                )

    return _pool


@contextmanager
def get_db_connection() -> Iterator[psycopg.Connection]:
    """
    Borrow a PostgreSQL connection from the shared pool.
    Commits on clean exit and rolls back on exception.
    """
    pool = get_connection_pool()
    with pool.connection() as conn:
        yield conn


def close_connection_pool() -> None:
    """
    Close the shared connection pool during application shutdown.
    """
    global _pool

    with _pool_lock:
        if _pool is not None:
            _pool.close()
            _pool = None
