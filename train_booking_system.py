


class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password


class Train:
    def __init__(self, name, source, routes, seats):
        self.name = name
        self.source = source
        self.routes = routes  
        
        # dict: destination -> price
        self.seats = seats


class Booking:
    def __init__(self, user, train, seats_booked, destination, price):
        self.user = user
        self.train = train
        self.seats_booked = seats_booked
        self.destination = destination
        self.price = price


# Data storage
users = [
    User("admin", "1234"),
    User("user1", "pass1")
]

trains = [
    Train("Express1", "Hyderabad", {"Vijayawada": 500, "Warangal": 300}, 50),
    Train("Express2", "Secunderabad", {"Bheemavaram": 450, "Vizag": 700}, 40),
    Train("Express3", "Shamshabad", {"Kazipet": 600, "Karimnagar": 550}, 30)
]

bookings = []


# Functions
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    for user in users:
        if user.username == username and user.password == password:
            print("Login successful")
            return user

    print("Invalid credentials")
    return None


def show_trains():
    print("\nAvailable Trains:")
    for i, train in enumerate(trains):
        print(f"{i+1}. {train.name} | From: {train.source} | Seats: {train.seats}")
        for dest, price in train.routes.items():
            print(f"   -> {dest} : {price}")


def book_ticket(current_user):
    show_trains()

    try:
        choice = int(input("Select train number: ")) - 1
        if choice < 0 or choice >= len(trains):
            print("Invalid choice")
            return

        train = trains[choice]

        destination = input("Enter destination: ")
        if destination not in train.routes:
            print("Destination not available")
            return

        seats = int(input("Enter number of seats: "))
        if seats <= 0:
            print("Invalid seat number")
            return

        if seats > train.seats:
            print("Not enough seats")
            return

        # Process booking
        train.seats -= seats
        price = train.routes[destination] * seats

        booking = Booking(current_user, train, seats, destination, price)
        bookings.append(booking)

        print(f"Booking successful! Total price: {price}")

    except ValueError:
        print("Invalid input")


def cancel_ticket(current_user):
    user_bookings = [b for b in bookings if b.user.username == current_user.username]

    if not user_bookings:
        print("No bookings found")
        return

    print("\nYour Bookings:")
    for i, b in enumerate(user_bookings):
        print(f"{i+1}. Train: {b.train.name}, Destination: {b.destination}, Seats: {b.seats_booked}")

    try:
        choice = int(input("Select booking to cancel: ")) - 1
        if choice < 0 or choice >= len(user_bookings):
            print("Invalid choice")
            return

        booking = user_bookings[choice]

        # Restore seats
        booking.train.seats += booking.seats_booked
        bookings.remove(booking)

        print("Ticket cancelled successfully")

    except ValueError:
        print("Invalid input")


def main():
    current_user = None

    while not current_user:
        current_user = login()

    while True:
        print("\n1. View Trains")
        print("2. Book Ticket")
        print("3. Cancel Ticket")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_trains()
        elif choice == "2":
            book_ticket(current_user)
        elif choice == "3":
            cancel_ticket(current_user)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


# Run program
if __name__ == "__main__":
    main()

