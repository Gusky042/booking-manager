import sqlite3

def create_table(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS bookings ("
        "id INTEGER PRIMARY KEY, "
        "name TEXT NOT NULL, "
        "service TEXT NOT NULL, "
        "date TEXT NOT NULL, "
        "time TEXT NOT NULL, "
        "UNIQUE (date, time))"
    )

def add_booking(conn, name, service, date, time):
    try:
        conn.execute(
            "INSERT INTO bookings (name, service, date, time) VALUES (?, ?, ?, ?)", 
            (name,service, date, time),
        )
    except sqlite3.IntegrityError:
        return False
    conn.commit()
    return True
    