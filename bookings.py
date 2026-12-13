import json
import os 
from datetime import datetime

# Make Booking
def make_booking(name, service, date, time):
    return {"name": name, "service": service, "date": date, "time": time}

# Checking for slot
def is_slot_taken(bookings, date, time):
    for booking in bookings:
        if booking["date"] == date and booking["time"] == time:
            return True
    return False

# Add Booking
def add_booking(bookings, name, service, date, time):
    if is_slot_taken(bookings, date, time):
       return False
    bookings.append(make_booking(name, service, date, time))
    return True

# Cancel already existing Booking
def cancel_booking(bookings, date, time):
    for booking in bookings:
        if booking["date"] == date and booking["time"] == time:
            bookings.remove(booking)
            return True
    return False

# Arrange booking by time and date
def slot_key(booking):
    return (booking["date"], booking["time"])

# list bookings with slot_key
def list_bookings(bookings):
    return sorted(bookings, key=slot_key)

# Save Booking in JSON file
def save_bookings(bookings, filename):
    with open(filename, "w") as f:
        json.dump(bookings, f, indent=2)

# Load Booking
def load_bookings(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# Parsing string to real date and time
def matches_format(text, fmt):
    try:
        parsed = datetime.strptime(text, fmt)
    except ValueError:
        return False
    return parsed.strftime(fmt) == text

# Validate Booking
def validate_booking(name, service, date, time):
    problems = []
    if not name.strip():
        problems.append("Name cannot be empty.")
    if not service.strip():
        problems.append("Service cannot be empty.")
    if not matches_format(date, "%Y-%m-%d"):
        problems.append("Date must look like 2026-12-20.")
    if not matches_format(time, "%H:%M"):
        problems.append("Time must look like 14:30 (24-hour clock).")
    return problems

# Testings 
bookings = []
assert add_booking(bookings, "Amaka", "braids", "2026-12-20", "14:00") is True
assert add_booking(bookings, "Chinonso", "haircut", "2026-12-20", "14:00") is False
assert len(bookings) == 1
assert add_booking(bookings, "Ebuka", "haircut", "2026-12-20", "15:00") is True
two = [make_booking("Amaka", "braids", "2026-12-20", "14:00"),
       make_booking("Chinonso", "haircut", "2026-12-20", "13:00")]
assert is_slot_taken(two, "2026-12-20", "13:00") is True
before = len(bookings)
assert cancel_booking(bookings, "2026-12-20", "14:00") is True
assert len(bookings) == before - 1

before = len(bookings)
assert cancel_booking(bookings, "2027-12-20", "12:00") is False
assert len(bookings) == before
bookings = [{"name": "Amaka", "service": "braids", "date": "2026-12-20", "time": "14:00"},
            {"name": "Chinonso", "service": "haircut", "date": "2026-12-20", "time": "15:00"},
            {"name": "Ebuka", "service": "haircut", "date": "2026-12-20", "time": "13:00"}]
result = list_bookings(bookings)
assert result[0]["time"] == "13:00"
assert result[1]["time"] == "14:00"
assert result[2]["time"] == "15:00"
assert bookings[0]["time"] == "14:00"


TEST_FILE = "test_bookings.json"
if os.path.exists(TEST_FILE):
    os.remove(TEST_FILE)

assert load_bookings(TEST_FILE) == []

saved = [make_booking("Amaka", "braids", "2026-12-20", "14:00")]
save_bookings(saved, TEST_FILE)
assert load_bookings(TEST_FILE) == saved

os.remove(TEST_FILE)
two_books = [make_booking("Dera", "Buzz-cut", "2026-12-10", "02:00"),
             make_booking("Ada", "deep wave", "2026-12-14", "03:00")
]
save_bookings(two_books, TEST_FILE) 
assert load_bookings(TEST_FILE) == two_books
os.remove(TEST_FILE)

empty_list = []
save_bookings(empty_list, TEST_FILE)
assert load_bookings(TEST_FILE) == []
os.remove(TEST_FILE)


assert validate_booking("Dera", "Buzz-cut", "2026-12-10", "02:00") == []
assert validate_booking("", "Buzz-cut", "2026-12-10", "02:00") == ["Name cannot be empty."]
assert validate_booking("Dera", "Buzz-cut", "2026-02-30", "02:00") == ["Date must look like 2026-12-20."]
assert validate_booking("Dera", "Buzz-cut", "2026-1-5", "02:00") == ["Date must look like 2026-12-20."]
assert validate_booking("Dera", "Buzz-cut", "2026-12-10", "9:30") == ["Time must look like 14:30 (24-hour clock)."]
assert validate_booking("", "Buzz-cut", "2026-02-30", "2:45") == ["Name cannot be empty.", 
                                                                  "Date must look like 2026-12-20.", 
                                                                  "Time must look like 14:30 (24-hour clock)."
                                                                  ]


print("All tests passed")

