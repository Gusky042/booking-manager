import sqlite3
from bookings import validate_booking
from bookings_db import create_table, add_booking, cancel_booking, list_bookings

DB_FILE = "bookings.db"

# Asking questions
def add_flow(conn):
    name = input("Please input your name: ").strip()
    service = input("Which service do you want: ").strip()
    date = input("Date must look like YYYY-MM-DD: ").strip()
    time = input("Time must look like HH:MM: ").strip()

    problems = validate_booking(name, service, date, time)
    
    if problems:
        for problem in problems:
            print("-", problem)
  
    else:
        added = add_booking(conn, name, service, date, time)
        if added:
            print("Booking added.")
        else:
            print("That slot is already taken")
    
# Canceling booking
def cancel_flow(conn):
    date = input("please input the date: ").strip()
    time = input("please input the time: ").strip()
   
    cancelled = cancel_booking(conn, date, time)
    if cancelled:
        print("Booking canceled.")
    else:
        print("No booking found at that date and time.")




# The main 
def main():
    conn = sqlite3.connect(DB_FILE)
    create_table(conn)
    while True:
        print()
        print("1) List bookings")
        print("2) Add a booking")
        print("3) Cancel a booking")
        print("4) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            bookings = list_bookings(conn)
            if not bookings:
                print("No bookings yet.")
            else:
                for booking in bookings:
                    print(f"{booking['date']} {booking['time']}  {booking['name']}  ({booking['service']})")
            
        elif choice == "2":
            add_flow(conn)
        
        elif choice == "3":
            cancel_flow(conn)
        elif choice == "4":
            print("Bye")
            break
        else:
            print("Please enter a number from 1 - 4")
    conn.close()


if __name__ == "__main__":
    main()