"""
SQLite storage for scraped headlines. Deduplicates by headline text
so re-scraping the same page doesn't create duplicate rows.
"""

import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "news.db")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS headlines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            headline TEXT NOT NULL UNIQUE,
            link TEXT,
            scraped_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_headlines(headlines: list) -> int:
    """
    Inserts new headlines, skipping duplicates.
    Returns the number of NEW headlines actually inserted.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    inserted = 0

    for item in headlines:
        try:
            cursor.execute(
                "INSERT INTO headlines (headline, link, scraped_at) VALUES (?, ?, ?)",
                (item["headline"], item["link"], datetime.utcnow().isoformat())
            )
            inserted += 1
        except sqlite3.IntegrityError:
            # Duplicate headline - already stored, skip it
            continue

    conn.commit()
    conn.close()
    return inserted


def get_all_headlines(limit: int = 200) -> list:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(
        "SELECT headline, link, scraped_at FROM headlines ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_stats() -> dict:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM headlines")
    total = cursor.fetchone()[0]
    cursor.execute("SELECT MAX(scraped_at) FROM headlines")
    last_scrape = cursor.fetchone()[0]
    conn.close()
    return {"total_headlines": total, "last_scrape": last_scrape}
