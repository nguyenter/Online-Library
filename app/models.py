from __future__ import annotations

from app.dao.dao import get_db_connection


def get_recent_books(limit: int = 6, category: str | None = None):
    connection = get_db_connection()
    if category:
        books = connection.execute(
            """
            SELECT id, title, author, category, published_year
            FROM books
            WHERE category = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (category, limit),
        ).fetchall()
    else:
        books = connection.execute(
            """
            SELECT id, title, author, category, published_year
            FROM books
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    connection.close()
    return books


def get_library_stats():
    connection = get_db_connection()
    stats = connection.execute(
        """
        SELECT
            COUNT(*) AS total_books,
            COUNT(DISTINCT author) AS total_authors,
            COUNT(DISTINCT category) AS total_categories
        FROM books
        """
    ).fetchone()
    connection.close()
    return stats


def get_book_by_id(book_id: int):
    connection = get_db_connection()
    book = connection.execute(
        """
        SELECT id, title, author, category, published_year
        FROM books
        WHERE id = ?
        """,
        (book_id,),
    ).fetchone()
    connection.close()
    return book
