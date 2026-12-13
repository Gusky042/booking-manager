import json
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

