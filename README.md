# Booking Manager

A simple command-line booking management system built with Python that allows users to create, view, and cancel appointments while preventing double bookings.

## What It Does

- **Add bookings:** Collects a customer's name, service, date, and time.
- **Validate booking details:** Checks that the name and service are not empty and that dates and times follow the required formats.
- **Prevent double bookings:** The database refuses a second booking at the same date and time.
- **List bookings:** Displays all saved bookings in chronological order by date and time.
- **Cancel bookings:** Removes an existing booking using its date and time.
- **Save bookings:** they are kept in an SQLite database file and stay between runs.


## How to Run It

### Requirements

- Tested with Python 3.14.
- The program itself needs no external packages.
- Only the tests need pytest. Install it once with `python -m pip install pytest`.
- then run `python -m pytest`

### 1. Clone the repository

```bash
git clone https://github.com/Gusky042/booking-manager.git
```



### 2. Navigate into the project folder

```bash
cd booking-manager
```

### 3. Run the application
A file called bookings.db is created automatically in the project folder the first time you run the program. It is not stored in the repository.

```bash
python main.py
```

On some systems, you may need to use:

```bash
python3 main.py
```

### 4. Follow the menu

When the application starts, you will see:

```text
1) List bookings
2) Add a booking
3) Cancel a booking
4) Quit
```

Enter a number to select an action.

**Input formats:**

- Date: `YYYY-MM-DD` (e.g. `2026-12-20`)
- Time: `HH:MM` using the 24-hour clock (e.g. `14:30`)

## How to Run the Tests

The project include tests that check the main booking functions and their expected behaviour.

**pytest tests (database and validation)**

```bash
python -m pytest
```

You should see `17 passed`.

**Original tests (plain script): run them with**

```bash
python test_bookings.py

```

Or:

```bash
python3 test_bookings.py

```

For the original script, you should see:

```text
All tests passed
```

The tests cover:

- test_bookings.py (original version): adding, duplicates, cancelling, sorting, saving and loading JSON, validation.

- test_bookings_db.py (database): the table refuses a duplicate slot, refuses a missing name, cancel returns True or False, and listing is sorted by date and time. Tests check row counts.

- test_validation.py: It gives validate_booking a table of inputs, some good and some bad, and checks that the function returns the right list of problems each time. For a good booking, that list is empty. One test runs once for each row of a table (parametrize). Each row is either a good booking (no problems) or a bad one (the exact problem messages). The cases include an impossible date, a name made only of spaces, and two problems at once

## Project Files

```text
booking-manager/
│
├── main.py
├── bookings.py
├── test_bookings.py
├── bookings_db.py
├── test_bookings_db.py
└── test_validation.py
 
```

- **`main.py`:** Contains the main application flow, user menu, and functions for collecting booking details and handling booking and cancellation requests.

- **`bookings.py`:** Contains the input validation and the original JSON-based booking functions.

- **`test_bookings.py`:** Contains assertions that test the booking functions to ensure they behave as expected.

- **`bookings_db.py`:** Contains the core booking logic. It creates the table, adds, cancels and lists bookings, and the database enforces the rules.


- **`test_bookings_db.py` :** pytest tests, where a fixture gives each test a fresh in-memory database.

- **`test_validation.py` :** pytest tests the validate_booking function using parametrize


## Design Decisions


- **SQLite:** the database finds, deletes and sorts for you, and enforces the rules.

- **Input validation:** Python's `datetime.strptime()` is used to check whether dates and times follow the required formats and the text is then written back with `datetime.strftime()` and compared, so a loosely written date is rejected. 

- **Sorting in the database:** bookings are sorted with ORDER BY date, time, so no sorting code is needed in Python.

- **Strict date format:** Dates are checked strictly (2026-01-05, not 2026-1-5), so the text sorting stays correct.

- **Automatic saving:** Every change is saved straight away, so a closed program loses nothing.

- **The booking's Identity:** The slot (date and time) is the booking's identity, so cancel uses it and not the name.

- **The past dates:** Past dates are allowed on purpose, so old bookings can be recorded.

- **Automated testing with assertions:** The `assert` statement is used to verify expected results for different booking operations and input scenarios.

- **UNIQUE (date, time):** This ensures that the database refuses a double booking.

- **? placeholders:** This ensures that the input is data, never part of the command to avoid SQL injection.

- **":memory:" in tests:** Each test gets a fresh, empty database, so tests cannot affect each other.

- **pytest fixture:** Each test asks for a fresh database, so tests cannot affect each other, and the setup is written once.

## What I Would Add Next

- **Edit bookings:** Allow customers to change their existing booking details.
- **Service availability:** Introduce a list of available services and validate customer selections against it.
- **Customer contact details:** Collect phone numbers or email addresses for booking confirmations.
- **Improved date and time validation:** Optionally reject past dates if the tool is used only for upcoming appointments.
- **The database handles all:** Move the old JSON bookings into the database.
- **More structured testing:** Convert the original tests in test_bookings.py to `pytest`.

## Technologies Used

- Python
- JSON
- SQL
- sqlite3
- `datetime`
- Python functions and modules
- Lists and dictionaries
- File handling
- Assertions for testing
- `pytest`

---

**Project Status:**  It now stores bookings in SQLite.

**Author:** Chiagozie
