
# HOTEL MANAGEMENT SYSTEM

class Hotel:

    def __init__(self):
        self.rooms = {
            101: {"type": "Single", "price": 1000, "status": "Available"},
            102: {"type": "Single", "price": 1000, "status": "Available"},
            103: {"type": "Double", "price": 2000, "status": "Available"},
            104: {"type": "Double", "price": 2000, "status": "Available"},
            105: {"type": "Deluxe", "price": 3000, "status": "Available"}
        }

        self.customers = {}

    # Display available rooms
    def display_rooms(self):

        print("\n--- AVAILABLE ROOMS ---")

        for room_no, details in self.rooms.items():

            if details["status"] == "Available":
                print("Room Number:", room_no)
                print("Room Type:", details["type"])
                print("Price per day: Rs.", details["price"])
                print("----------------------")

    # Book a room
    def book_room(self):

        name = input("Enter Customer Name: ")
        phone = input("Enter Phone Number: ")

        self.display_rooms()

        room_no = int(input("Enter Room Number: "))

        if room_no in self.rooms:

            if self.rooms[room_no]["status"] == "Available":

                days = int(input("Enter Number of Days: "))

                if days > 0:

                    self.rooms[room_no]["status"] = "Booked"

                    self.customers[room_no] = {
                        "name": name,
                        "phone": phone,
                        "days": days
                    }

                    print("\nRoom Booked Successfully!")

                else:
                    print("Number of days must be greater than zero.")

            else:
                print("Sorry! Room is already booked.")

        else:
            print("Invalid Room Number!")

    # View customer details
    def view_customer(self):

        room_no = int(input("Enter Room Number: "))

        if room_no in self.customers:

            customer = self.customers[room_no]

            print("\n--- CUSTOMER DETAILS ---")
            print("Customer Name:", customer["name"])
            print("Phone Number:", customer["phone"])
            print("Room Number:", room_no)
            print("Number of Days:", customer["days"])

        else:
            print("No Customer Found!")

    # Generate bill
    def generate_bill(self):

        room_no = int(input("Enter Room Number: "))

        if room_no in self.customers:

            customer = self.customers[room_no]

            price = self.rooms[room_no]["price"]
            days = customer["days"]

            total = price * days

            print("\n--- HOTEL BILL ---")
            print("Customer Name:", customer["name"])
            print("Room Number:", room_no)
            print("Room Price: Rs.", price)
            print("Number of Days:", days)
            print("Total Amount: Rs.", total)

        else:
            print("No Booking Found!")

    # Check out
    def checkout(self):

        room_no = int(input("Enter Room Number: "))

        if room_no in self.customers:

            self.generate_checkout_bill(room_no)

            self.rooms[room_no]["status"] = "Available"

            del self.customers[room_no]

            print("Checkout Successful!")

        else:
            print("Room is not booked!")

    # Checkout bill
    def generate_checkout_bill(self, room_no):

        customer = self.customers[room_no]

        price = self.rooms[room_no]["price"]
        days = customer["days"]

        total = price * days

        print("\n--- FINAL BILL ---")
        print("Customer Name:", customer["name"])
        print("Room Number:", room_no)
        print("Total Days:", days)
        print("Total Amount: Rs.", total)


# OBJECT CREATION
hotel = Hotel()

# MAIN MENU
while True:

    print("\n================================")
    print("       HOTEL MANAGEMENT SYSTEM")
    print("================================")

    print("1. Display Available Rooms")
    print("2. Book a Room")
    print("3. View Customer Details")
    print("4. Generate Bill")
    print("5. Check Out")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        hotel.display_rooms()

    elif choice == "2":
        hotel.book_room()

    elif choice == "3":
        hotel.view_customer()

    elif choice == "4":
        hotel.generate_bill()

    elif choice == "5":
        hotel.checkout()

    elif choice == "6":
        print("Thank You for Visiting Our Hotel!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
