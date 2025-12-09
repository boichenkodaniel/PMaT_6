
from fastapi import FastAPI
import sqlite3

app = FastAPI()

conn = sqlite3.connect('simple.db')
conn.execute('CREATE TABLE IF NOT EXISTS items (name TEXT)')
conn.close()

@app.get("/")
def index():
    return {"message": "FastAPI с базой данных"}

@app.get("/items")
def get_items():
    conn = sqlite3.connect('simple.db')
    items = conn.execute('SELECT rowid, * FROM items').fetchall()
    conn.close()
    return {"items": items}

@app.post("/items")
def add_item(name: str):
    conn = sqlite3.connect('simple.db')
    conn.execute('INSERT INTO items (name) VALUES (?)', (name,))
    conn.commit()
    conn.close()
    return {"added": name}

@app.put("/items/{item_id}")
def update_item(item_id: int, name: str):
    conn = sqlite3.connect('simple.db')
    conn.execute('UPDATE items SET name = ? WHERE rowid = ?', (name, item_id))
    conn.commit()
    conn.close()
    return {"updated": item_id, "new_name": name}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    conn = sqlite3.connect('simple.db')
    conn.execute('DELETE FROM items WHERE rowid = ?', (item_id,))
    conn.commit()
    conn.close()
    return {"deleted": item_id}


import uvicorn
uvicorn.run(app)