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
bookings = [make_booking("Amaka", "braids", "2026-12-20", "14:00")]
added = add_booking(bookings, "Chinonso", "haircut", "2026-12-20", "13:00")
print(added)  
