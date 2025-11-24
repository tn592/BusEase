from bus import Bus


class Passenger:
    def __init__(self, name, phone, bus):
        self.name = name
        self.phone = phone
        self.bus = bus


class Admin:
    def __init__(self, username="admin", password="1234"):
        self.username = username
        self.password = password
        self.logged_in = False

    def login(self):
        user = input("Enter admin username: ")
        passwrd = input("Enter admin password: ")
        if self.username == user and self.password == passwrd:
            self.logged_in = True
            print("Logged in")
        else:
            print("Invalid data")

    def add_bus(self, number, route, seats, system):
        seats = int(seats)
        newbus = Bus(number, route, seats)
        system.buses_list.append(newbus)
        print("New bus added")

    def admin_menu(self, system):
        while self.logged_in:
            print("Admin Menu")
            print("1. Add bus\n2. View all buses\n3. Logout")
            choice = input("Choose option: ")
            if choice == "1":
                number = input("Enter bus number: ")
                route = input("Enter bus route: ")
                seats = input("Enter total seats: ")

                if seats.isdigit():
                    self.add_bus(number, route, seats, system)
            elif choice == "2":
                system.show_buses()
            elif choice == "3":
                self.logged_in = False
                print("Logged out.")
            else:
                print("Invalid input.")
