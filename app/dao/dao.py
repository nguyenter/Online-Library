from __future__ import annotations

import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
DB_PATH = BASE_DIR / "library.db"


def get_db_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_database() -> None:
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            category TEXT NOT NULL,
            published_year INTEGER NOT NULL
        )
        """
    )

    total_books = cursor.execute("SELECT COUNT(*) AS count FROM books").fetchone()["count"]
    if total_books == 0:
        cursor.executemany(
            """
            INSERT INTO books (title, author, category, published_year)
            VALUES (?, ?, ?, ?)
            """,
            [
                ("Python Co Ban", "Nguyen Van A", "Lap trinh", 2023),
                ("Flask Tu A-Z", "Tran Thi B", "Web Development", 2024),
                ("Co So Du Lieu Thuc Hanh", "Le Van C", "Database", 2022),
            ],
        )

    connection.commit()
    connection.close()
