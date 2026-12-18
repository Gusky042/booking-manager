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


def cancel_booking(conn, date, time):
    cur = conn.execute("DELETE FROM bookings WHERE date = ? AND time = ?",
                 (date, time),
                 )
    conn.commit()
    if cur:
        return cur.rowcount > 0
    return False

def list_bookings(conn):
    cur = conn.execute("SELECT name, service, date, time FROM bookings "
                       "ORDER BY date, time"
                       ) 
    result = []
    for r in cur.fetchall():
        result.append({"name": r[0], "service": r[1], "date":r[2], "time" : r[3]})
    return result