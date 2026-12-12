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
bookings = []

assert add_booking(bookings, "Amaka", "braids", "2026-12-20", "14:00") is True
assert add_booking(bookings, "Chinonso", "haircut", "2026-12-20", "14:00") is False
assert len(bookings) == 1
assert add_booking(bookings, "Ebuka", "haircut", "2026-12-20", "15:00") is True
two = [make_booking("Amaka", "braids", "2026-12-20", "14:00"),
       make_booking("Chinonso", "haircut", "2026-12-20", "13:00")]
assert is_slot_taken(two, "2026-12-20", "13:00") is True
print("All tests passed")

