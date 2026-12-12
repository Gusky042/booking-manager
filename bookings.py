def make_booking(name, service, date, time):
    return {"name": name, "service": service, "date": date, "time": time}


def is_slot_taken(bookings, date, time):
    for booking in bookings:
        if booking["date"] == date and booking["time"] == time:
            return True
    return False

def add_booking(bookings, name, service, date, time):
    if is_slot_taken(bookings, date, time):
       return False
    bookings.append(make_booking(name, service, date, time))
    return True

def cancel_booking(bookings, date, time):
    for booking in bookings:
        if booking["date"] == date and booking["time"] == time:
            bookings.remove(booking)
            return True
    return False

def slot_key(booking):
    return (booking["date"], booking["time"])


def list_bookings(bookings):
    return sorted(bookings, key=slot_key)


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
print("All tests passed")

