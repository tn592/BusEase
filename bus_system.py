from users import Admin, Passenger


class BusSystem:
    def __init__(self):
        self.buses_list = []
        self.passengers_list = []
        self.admin = Admin()

    def show_buses(self):
        if not self.buses_list:
            print("Bus not available")
        for bus in self.buses_list:
            print(
                f"Bus {bus.number}\tAvailable seats: {bus.available_seats()}\tRoute: {bus.route}\tFare: 500"
            )

    def book_ticket(self, bus_number, name, phone):
        bus = None
        for b in self.buses_list:
            if b.number == bus_number:
                bus = b
                break

        if bus is None:
            print("Bus not found.")
        elif bus.book_seat():
            passenger = Passenger(name, phone, bus)
            self.passengers_list.append(passenger)
            print("Ticket booked, fare: 500 taka")
        else:
            print("No seat available")
