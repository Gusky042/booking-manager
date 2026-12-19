import pytest

from bookings import validate_booking

@pytest.mark.parametrize("name, service, date, time, expected", [
    ("Emeka", "Haircut", "2026-12-20", "14:30", []),
    ("", "Haircut", "2026-12-20", "14:30", ["Name cannot be empty."]),
    ("Emeka", "", "2026-12-20", "14:30", ["Service cannot be empty."]),
    ("Emeka", "Haircut", "2026-1-5", "14:30", ["Date must look like 2026-12-20."]),
    ("Emeka", "Haircut", "2026-12-20", "2:30", ["Time must look like 14:30 (24-hour clock)."]),
    ("Emeka", "Haircut", "2026-02-30", "14:30", ["Date must look like 2026-12-20."]),
    ("Emeka", "", "2026-12-20", "25:00", ["Service cannot be empty.","Time must look like 14:30 (24-hour clock)."]),
    (" ", "Haircut", "2026-12-20", "14:30", ["Name cannot be empty."]),
    
])


def test_validate_booking(name, service, date, time, expected):
    assert validate_booking(name, service, date, time) == expected