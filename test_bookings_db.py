import sqlite3
import pytest

from bookings_db import create_table, add_booking, cancel_booking, list_bookings


@pytest.fixture
def conn():
    connection = sqlite3.connect(":memory:")
    create_table(connection)
    return connection


def test_good_booking_is_added(conn):
    assert add_booking(conn, "Emeka", "Polish", "2026-12-26", "09:00") is True
    assert len(conn.execute("SELECT * FROM bookings").fetchall()) == 1


def test_same_slot_is_refused(conn):
    assert add_booking(conn, "Agozie", "Money", "2026-12-29", "10:00") is True
    assert add_booking(conn, "Emma", "Fan", "2026-12-29", "10:00") is False
    assert len(conn.execute("SELECT * FROM bookings").fetchall()) == 1

    
def test_different_time_on_same_date_is_accepted(conn):
    assert add_booking(conn, "Ada", "Nails", "2026-12-29", "09:00") is True
    assert add_booking(conn, "Prisca", "Gel", "2026-12-29", "10:00") is True
    assert len(conn.execute("SELECT * FROM bookings").fetchall()) == 2


def test_missing_name_is_refused(conn):
    assert add_booking(conn, None, "Nails", "2026-12-29", "09:00") is False
    assert len(conn.execute("SELECT * FROM bookings").fetchall()) == 0


def test_cancel_existing_booking(conn):
    assert add_booking(conn, "Prisca", "Gel", "2026-12-29", "10:00") is True
    assert cancel_booking(conn, "2026-12-29", "10:00") is True
    assert len(conn.execute("SELECT * FROM bookings").fetchall()) == 0


def test_cancel_missing_booking(conn):
    assert add_booking(conn, "Ada", "Nails", "2026-12-29", "09:00") is True
    assert cancel_booking(conn, "2026-12-30", "10:00") is False
    assert len(conn.execute("SELECT * FROM bookings").fetchall()) == 1


def test_cancel_one_of_two_keeps_the_other(conn):
    assert add_booking(conn, "Emeka", "Polish", "2026-12-26", "09:00") is True
    assert add_booking(conn, "Emma", "Fan", "2026-12-29", "10:00") is True
    assert cancel_booking(conn, "2026-12-29", "10:00") is True
    rows = conn.execute("SELECT name FROM bookings").fetchall()
    assert rows == [("Emeka",)]


def test_list_is_sorted_by_date_and_time(conn):
    assert add_booking(conn, "Emeka", "Polish", "2026-12-26", "12:00") is True
    assert add_booking(conn, "Emma", "Fan", "2026-12-26", "10:00") is True 
    assert add_booking(conn, "Ada", "Nails", "2026-12-26", "07:00") is True
    result = list_bookings(conn)
    assert len(result) == 3
    assert result[0]["time"] == "07:00"
    assert result[1]["time"] == "10:00"
    assert result[2]["time"] == "12:00"


def test_list_of_empty_table_is_empty(conn):
    assert list_bookings(conn) == []

