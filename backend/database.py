import sqlite3

def init_db():
    conn = sqlite3.connect("data/events.db")
    conn.execute("""CREATE TABLE IF NOT EXISTS events
        (id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT, event TEXT, category TEXT, priority TEXT, temperature INTEGER)""")
    conn.commit()
    conn.close()

def save_event(data):
    init_db()
    conn = sqlite3.connect("data/events.db")
    conn.execute("INSERT INTO events (timestamp,event,category,priority,temperature) VALUES (?,?,?,?,?)",
                 (data["timestamp"], data["event"], data["category"], data["priority"], data["temperature"]))
    conn.commit()
    conn.close()

def get_events():
    init_db()
    conn = sqlite3.connect("data/events.db")
    rows = conn.execute("SELECT * FROM events ORDER BY id DESC").fetchall()
    conn.close()
    return rows