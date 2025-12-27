import sqlite3
import os

os.makedirs("data", exist_ok=True)

conn = sqlite3.connect("data/database.sqlite")
conn.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    value TEXT NOT NULL
)
""")
conn.commit()
conn.close()

print("Base initialisée")
