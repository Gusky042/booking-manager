from bookings import load_bookings, list_bookings

FILENAME = "bookings.json"


def main():
    bookings = load_bookings(FILENAME)
    while True:
        print()
        print("1) List bookings")
        print("2) Add a booking (coming soon)")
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
            print("Coming soon")
        elif choice == "3":
            print("Coming soon")
        elif choice == "4":
            print("Bye")
            break
        else:
            print("Please enter a number from 1 - 4")


if __name__ == "__main__":
    main()