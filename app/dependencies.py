import sqlite3

from fastapi import Depends

from app.database import get_connection
from app.url_repo import UrlRepo


def get_connection_dep() -> sqlite3.Connection:
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def get_url_repo(
    conn: sqlite3.Connection = Depends(get_connection_dep),
) -> UrlRepo:
    return UrlRepo(conn)
