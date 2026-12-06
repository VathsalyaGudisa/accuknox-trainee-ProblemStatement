
import sqlite3
import requests
from pathlib import Path

url = "https://openlibrary.org/search.json"

# Fetch books from the API
response = requests.get(
    url,
    params={"q": "python programming", "limit": 10},
    timeout=15
)
response.raise_for_status()

books = response.json().get("docs", [])

print("Books fetched:", len(books))

# Create database inside books_api folder
db_path = Path(__file__).parent / "books.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    work_key TEXT UNIQUE,
    title TEXT NOT NULL,
    author TEXT,
    publication_year INTEGER
)
""")

# Insert book details
inserted = 0

for book in books:
    title = book.get("title")
    key = book.get("key")
    authors = book.get("author_name", [])
    author = ", ".join(authors) if authors else "Unknown"
    year = book.get("first_publish_year")

    if title:
        cursor.execute("""
        INSERT OR IGNORE INTO books
        (work_key, title, author, publication_year)
        VALUES (?, ?, ?, ?)
        """, (key, title, author, year))

        inserted += cursor.rowcount

conn.commit()

# Retrieve and display stored books
cursor.execute("""
SELECT title, author, publication_year
FROM books
ORDER BY title
""")

records = cursor.fetchall()

print("New records inserted:", inserted)
print("\nBooks stored in database:")

for book in records:
    print("\nTitle:", book[0])
    print("Author:", book[1])
    print("Publication Year:", book[2] if book[2] is not None else "Not available")

print("\nTotal records:", len(records))

conn.close()
