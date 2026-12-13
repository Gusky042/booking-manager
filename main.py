from bookings import (load_bookings, list_bookings, validate_booking,  
                      add_booking, save_bookings)

FILENAME = "bookings.json"

# Asking questions
def add_flow(bookings):
    name = input("Please input your name: ").strip()
    service = input("Which service do you want: ").strip()
    date = input("Date must look like YYYY-MM-DD: ").strip()
    time = input("Time must look like HH:MM: ").strip()

    problems = validate_booking(name, service, date, time)
    
    if problems:
        for problem in problems:
            print("-", problem)
  
    else:
        added = add_booking(bookings, name, service, date, time)
        if added:
            save_bookings(bookings, FILENAME)
            print("Booking added.")
        else:
            print("That slot is already taken")
    

# The main 
def main():
    bookings = load_bookings(FILENAME)
    while True:
        print()
        print("1) List bookings")
        print("2) Add a booking")
        print("3) Cancel a booking (coming soon)")
        print("4) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            if not bookings:
                print("no bookings yet")
            else:
                for booking in list_bookings(bookings):
                    print(f"{booking['date']} {booking['time']}  {booking['name']}  ({booking['service']})")
            
        elif choice == "2":
            add_flow(bookings)
            
        elif choice == "3":
            print("Coming soon")
        elif choice == "4":
            print("Bye")
            break
        else:
            print("Please enter a number from 1 - 4")



if __name__ == "__main__":
    main()