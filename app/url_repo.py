from typing import Optional
import sqlite3

class UrlRepo:
    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn

    def get_by_code(self, code: str) -> Optional[str]:
        cursor = self._conn.cursor()
        cursor.execute(
            "SELECT original_url FROM urls WHERE code = ?",
            (code,),
        )
        row = cursor.fetchone()
        return row[0] if row else None

    def create(self, code: str, original_url: str) -> str:
        cursor = self._conn.cursor()
        cursor.execute(
            "SELECT code FROM urls WHERE original_url = ?",
            (original_url,),
        )
        row = cursor.fetchone()
        if row:
            return row[0]
        else:
            self._conn.execute(
                "INSERT INTO urls (code, original_url) VALUES (?, ?)",
                (code, original_url),
            )
            self._conn.commit()
            return code
