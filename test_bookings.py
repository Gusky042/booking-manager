import os
from bookings import (make_booking, is_slot_taken, add_booking,
                      cancel_booking, list_bookings, save_bookings,
                      load_bookings, validate_booking)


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

