# Booking Manager

A simple command-line booking management system built with Python that allows users to create, view, and cancel appointments while preventing double bookings.

## What It Does

- **Add bookings:** Collects a customer's name, service, date, and time.
- **Validate booking details:** Checks that the name and service are not empty and that dates and times follow the required formats.
- **Prevent double bookings:** Checks whether a date and time slot is already occupied before adding a new booking.
- **List bookings:** Displays all saved bookings in chronological order by date and time.
- **Cancel bookings:** Removes an existing booking using its date and time.
- **Save bookings:** Stores booking information in a JSON file so that bookings are preserved when the program closes.
- **Load bookings:** Retrieves previously saved bookings when the program starts.

## How to Run It

### Requirements

- Tested with Python 3.14.
- No external Python packages are required. The project uses Python's built-in modules.

### 1. Clone the repository

```bash
git clone https://github.com/Gusky042/booking-manager.git
```



### 2. Navigate into the project folder

```bash
cd booking-manager
```

### 3. Run the application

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

The project includes a test script that checks the main booking functions and their expected behaviour.

Run the tests using:

```bash
python test_bookings.py
```

Or:

```bash
python3 test_bookings.py
```

If all tests pass, you should see:

```text
All tests passed
```

The tests cover:

- Adding valid bookings.
- Preventing duplicate date and time slots.
- Checking whether a booking slot is occupied.
- Cancelling existing bookings.
- Handling cancellation attempts for bookings that do not exist.
- Sorting bookings by date and time.
- Saving and loading bookings from JSON files.
- Validating customer details, dates, and times.

## Project Files

```text
booking-manager/
│
├── main.py
├── bookings.py
└── test_bookings.py
 
```

- **`main.py`:** Contains the main application flow, user menu, and functions for collecting booking details and handling booking and cancellation requests.

- **`bookings.py`:** Contains the core booking logic, including creating bookings, checking available slots, adding and cancelling bookings, sorting, validating input, and saving/loading data.

- **`test_bookings.py`:** Contains assertions that test the booking functions to ensure they behave as expected.



## Design Decisions

- **Separation of concerns:** The application flow is kept in `main.py`, while the core booking operations are placed in `bookings.py`. This makes the code easier to understand, maintain, and test.

- **Functions for individual tasks:** Each function handles a specific responsibility, such as validating details, checking availability, adding bookings, or saving data. This avoids putting the entire application logic in one large function.

- **JSON for data storage:** JSON provides a simple way to store and retrieve booking records without requiring a database.

- **Input validation:** Python's `datetime.strptime()` is used to check whether dates and times follow the required formats and the text is then written back with `datetime.strftime()` and compared, so a loosely written date is rejected. 

- **Duplicate prevention:** Before adding a booking, the program checks whether another booking already occupies the requested date and time.

- **Sorting without modifying the original list:** The `sorted()` function is used to display bookings in chronological order while keeping the original booking list unchanged.

- **Strict date format:** Dates are checked strictly (2026-01-05, not 2026-1-5), so the text sorting stays correct.

- **Automatic saving:** Every change is saved straight away, so a closed program loses nothing.

- **The booking's Identity:** The slot (date and time) is the booking's identity, so cancel uses it and not the name.

- **The past dates:** Past dates are allowed on purpose, so old bookings can be recorded.

- **Automated testing with assertions:** The `assert` statement is used to verify expected results for different booking operations and input scenarios.

## What I Would Add Next

- **Edit bookings:** Allow customers to change their existing booking details.
- **Service availability:** Introduce a list of available services and validate customer selections against it.
- **Customer contact details:** Collect phone numbers or email addresses for booking confirmations.
- **Improved date and time validation:** Optionally reject past dates if the tool is used only for upcoming appointments.
- **Database integration:** Replace JSON storage with SQLite as the application grows.
- **More structured testing:** Expand the tests using the `pytest` library.

## Technologies Used

- Python
- JSON
- `datetime`
- Python functions and modules
- Lists and dictionaries
- File handling
- Assertions for testing

---

**Project Status:** Completed basic command-line booking functionality. Further improvements are planned.

**Author:** Chiagozie
