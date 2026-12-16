from bookings_db import create_table, add_booking
import sqlite3

conn = sqlite3.connect(":memory:")
create_table(conn)

assert add_booking(conn, "Emeka", "Polish", "2026-12-26", "09:00") is True
assert add_booking(conn, "Emeka", "Polish", "2026-12-26", "09:00") is False
assert len(conn.execute("SELECT * FROM bookings").fetchall()) == 1
conn = sqlite3.connect(":memory:")
create_table(conn)
assert add_booking(conn, "Agozie", "Egg", "2026-12-26", "10:00") is True

conn = sqlite3.connect(":memory:")
create_table(conn)
assert add_booking(conn, None, "Polish", "2026-12-27", "09:00") is False

print("All tests passed")