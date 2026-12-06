
import csv
import sqlite3
from pathlib import Path

# File paths
folder = Path(__file__).parent
csv_file = folder / "users.csv"
db_file = folder / "users.db"

# Connect to SQLite database
conn = sqlite3.connect(db_file)
cursor = conn.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

# Read CSV and insert records
with open(csv_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["name"].strip()
        email = row["email"].strip()

        if name and email:
            cursor.execute("""
            INSERT OR IGNORE INTO users (name, email)
            VALUES (?, ?)
            """, (name, email))

conn.commit()

# Retrieve and display users
cursor.execute("SELECT name, email FROM users")
users = cursor.fetchall()

print("Users stored in database:")

for user in users:
    print("Name:", user[0])
    print("Email:", user[1])
    print()

print("Total users:", len(users))

conn.close()
