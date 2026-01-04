import sqlite3

def save_call(data, call_id):
    conn = sqlite3.connect("calls.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS calls (
        id TEXT,
        name TEXT,
        phone TEXT,
        purpose TEXT
    )
    """)

    cur.execute(
        "INSERT INTO calls VALUES (?,?,?,?)",
        (call_id, data["name"], data["phone"], data["purpose"])
    )

    conn.commit()
    conn.close()
