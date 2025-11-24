from bus_system import BusSystem


class UserMenu:
    def __init__(self, system):
        self.system = system

    def user_book_ticket(self):
        bus_number = input("Enter bus number: ")
        name = input("Enter your name: ")
        phone = input("Enter your phone number: ")
        self.system.book_ticket(bus_number, name, phone)

    def user_menu(self):
        while True:
            print("User Menu")
            print("1. Admin login\n2. Book ticket\n3. View buses\n4. Exit")
            choice = input("Choose option: ")
            if choice == "1":
                self.system.admin.login()
                if self.system.admin.logged_in:
                    self.system.admin.admin_menu(self.system)
            elif choice == "2":
                self.user_book_ticket()
            elif choice == "3":
                self.system.show_buses()
            elif choice == "4":
                break
            else:
                print("Invalid input")


system = BusSystem()
menu = UserMenu(system)
menu.user_menu()
