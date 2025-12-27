from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

DB_PATH = "data/database.sqlite"

app = FastAPI()

class Item(BaseModel):
    name: str
    value: str

def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/items")
def get_items():
    db = get_db()
    rows = db.execute("SELECT * FROM items").fetchall()
    return [dict(r) for r in rows]

@app.post("/items")
def add_item(item: Item):
    db = get_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO items (name, value) VALUES (?, ?)",
        (item.name, item.value)
    )
    db.commit()
    return {"id": cur.lastrowid}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    db = get_db()
    db.execute(
        "UPDATE items SET name=?, value=? WHERE id=?",
        (item.name, item.value, item_id)
    )
    db.commit()
    return {"status": "ok"}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    db = get_db()
    db.execute("DELETE FROM items WHERE id=?", (item_id,))
    db.commit()
    return {"status": "ok"}
