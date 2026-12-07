import requests
import sqlite3


url = "https://openlibrary.org/search.json?q=python&limit=10"

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    data = response.json()
except requests.RequestException as error:
    print("API error:", error)
    raise SystemExit(1)


conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT,
    year INTEGER,
    UNIQUE(title, author, year)
)
""")


for book in data.get("docs", []):
    title = book.get("title", "Unknown")
    authors = book.get("author_name", [])
    author = authors[0] if authors else "Unknown"
    year = book.get("first_publish_year")

    cursor.execute("""
        INSERT OR IGNORE INTO books (title, author, year)
        VALUES (?, ?, ?)
    """, (title, author, year))

conn.commit()


cursor.execute("SELECT title, author, year FROM books")
print("\nBooks stored in database:")

for row in cursor.fetchall():
    print(row)

conn.close()
print("\nTask 1 completed.")
