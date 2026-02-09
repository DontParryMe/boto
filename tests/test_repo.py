import sqlite3
import pytest
from app.url_repo import UrlRepo

@pytest.fixture
def in_memory_repo():
    conn = sqlite3.connect(":memory:")
    conn.execute("""
        CREATE TABLE urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            original_url TEXT UNIQUE NOT NULL
        )
    """)
    repo = UrlRepo(conn)
    yield repo
    conn.close()

def test_create_and_get_by_code(in_memory_repo):
    repo = in_memory_repo
    code = "abc123"
    url = "https://example.com"

    repo.create(code=code, original_url=url)
    assert repo.get_by_code(code) == url

    duplicate_code = repo.create(code="other", original_url=url)
    assert duplicate_code == code
