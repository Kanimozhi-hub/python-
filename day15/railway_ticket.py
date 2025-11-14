
class BookingFullError(Exception):
    def __init__(self, message="All seats are booked! No more tickets available."):
        super().__init__(message)

# Data structures
available_seats = {
    "Sleeper": 3,
    "AC": 2,
    "General": 5
}

booked_tickets = []

# Function to display available seats
def show_available_seats():
    print("\nAvailable Seats by Type:")
    print("-" * 35)
    for seat, count in available_seats.items():
        print(f"{seat:10}: {count} seats left")
    print("-" * 35)

# Book a ticket
def book_ticket():
    try:
        name = input("Enter passenger name: ").strip()
        if not name.isalpha():
            raise ValueError("Name must contain only letters (no numbers or symbols).")

        print("\nSeat Types:")
        for i, seat in enumerate(available_seats.keys(), start=1):
            print(f"{i}. {seat}")
        seat_choice = int(input("Select seat type (1-3): ")) - 1

        seat_types = list(available_seats.keys())

        if seat_choice not in range(len(seat_types)):
            raise IndexError("Invalid seat selection!")

        seat_type = seat_types[seat_choice]

        if available_seats[seat_type] <= 0:
            raise BookingFullError()

        destination = input("Enter destination: ").title().strip()

        ticket = {
            "Name": name.title(),
            "Destination": destination,
            "Seat Type": seat_type
        }

        booked_tickets.append(ticket)
        available_seats[seat_type] -= 1
        print(f" Ticket booked successfully for {name.title()} to {destination} ({seat_type}).")

    except ValueError as e:
        print("", e)
    except IndexError as e:
        print("", e)
    except BookingFullError as e:
        print("", e)

# Cancel a ticket
def cancel_ticket():
    try:
        if not booked_tickets:
            print("\nNo tickets booked yet!")
            return

        name = input("Enter passenger name to cancel: ").title().strip()
        found = False

        for ticket in booked_tickets:
            if ticket["Name"] == name:
                available_seats[ticket["Seat Type"]] += 1
                booked_tickets.remove(ticket)
                print(f" Ticket for {name} has been canceled successfully.")
                found = True
                break

        if not found:
            raise ValueError("Passenger not found!")

    except ValueError as e:
        print("", e)

# View ticket details
def view_tickets():
    if not booked_tickets:
        print("\nNo tickets booked yet!")
    else:
        print("\nBooked Tickets:")
        print("-" * 50)
        for i, ticket in enumerate(booked_tickets, start=1):
            print(f"{i}. {ticket['Name']} - {ticket['Destination']} ({ticket['Seat Type']})")
        print("-" * 50)

# Main Menu
while True:
    print("\n===== RAILWAY TICKET BOOKING SYSTEM =====")
    print("1. Show Available Seats")
    print("2. Book Ticket")
    print("3. Cancel Ticket")
    print("4. View All Tickets")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        show_available_seats()
    elif choice == '2':
        book_ticket()
    elif choice == '3':
        cancel_ticket()
    elif choice == '4':
        view_tickets()
    elif choice == '5':
        print(" Thank you for using the Railway Ticket Booking System!")
        break
    else:
        print(" Invalid choice! Please select between 1-5.")
