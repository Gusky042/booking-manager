from bookings_db import (create_table, add_booking, cancel_booking, list_bookings)
import sqlite3

conn = sqlite3.connect(":memory:")
create_table(conn)

# Add booking tests
assert add_booking(conn, "Emeka", "Polish", "2026-12-26", "09:00") is True
assert add_booking(conn, "Emeka", "Polish", "2026-12-26", "09:00") is False
assert len(conn.execute("SELECT * FROM bookings").fetchall()) == 1
conn = sqlite3.connect(":memory:")
create_table(conn)
assert add_booking(conn, "Agozie", "Egg", "2026-12-26", "10:00") is True

conn = sqlite3.connect(":memory:")
create_table(conn)
assert add_booking(conn, None, "Polish", "2026-12-27", "09:00") is False

# Cnacel booking tests
conn = sqlite3.connect(":memory:")
create_table(conn)
add_two = [ add_booking(conn, "Emeka", "Polish", "2026-12-26", "09:00"),
           add_booking(conn, "Agozie", "Egg", "2026-12-26", "10:00")
]

assert cancel_booking(conn, "2026-12-26", "10:00") is True
assert len(conn.execute("SELECT * FROM bookings").fetchall()) == 1

conn = sqlite3.connect(":memory:")
create_table(conn)
adding = add_booking(conn, "Emeka", "Polish", "2026-12-26", "09:00") 
assert cancel_booking(conn, "2027-12-09", "12:00") is False
assert len(conn.execute("SELECT * FROM bookings").fetchall()) == 1

conn = sqlite3.connect(":memory:")
create_table(conn)
add_two = [ add_booking(conn, "Emeka", "Polish", "2026-12-26", "09:00"),
           add_booking(conn, "Agozie", "Egg", "2026-12-26", "10:00")
]
assert cancel_booking(conn, "2026-12-26", "10:00") is True
rows = conn.execute("SELECT name FROM bookings").fetchall()
assert rows == [("Emeka",)]

conn = sqlite3.connect(":memory:")
create_table(conn)
add_three = [ add_booking(conn, "Emeka", "Polish", "2026-12-26", "14:00"),
           add_booking(conn, "Agozie", "Egg", "2026-12-26", "15:00"),
           add_booking(conn, "Igwe", "Indomie", "2026-12-26", "13:00" )
]
result = list_bookings(conn)
print(result)
assert len(result) == 3
assert result[0]["time"] == "13:00"
assert result[1]["time"] == "14:00"
assert result[2]["time"] == "15:00"
assert result[0]["name"] == "Igwe"

conn = sqlite3.connect(":memory:")
create_table(conn)
assert list_bookings(conn) == []

print("All tests passed")