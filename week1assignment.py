class BusPass:
    transit_name = "Tashkent Metro"
    min_fare = 3
    total_passes = 0
    def __init__(self, holder, balance=0, rides = None):
        self.holder = holder
        self.balance = balance
        self.rides = []
        BusPass.total_passes += 1
    def load_pass(self, amount):
        if amount > 0:
            self.balance += amount
            self.rides.append("+" + str(amount))
            print(f"Loaded {amount}. Balance: {self.balance}")
    def take_ride(self, fare):
        if self.balance - fare >= BusPass.min_fare:
            self.rides.append("-" + str(fare))
            self.balance -= fare
            print(f"Charged {fare}. Balance: {self.balance}")
        else:
            print("Insufficient balance for ride")
    def display_pass(self):
          print(f"Holder: {self.holder}, Balance: {self.balance}, Transit: {self.transit_name}")
    def show_rides(self):
        for entry in self.rides:
            print(entry)
 
p = BusPass("Jamshid", 10)
p.display_pass()
p.load_pass(20)
p.take_ride(5)
p.take_ride(8)
p.show_rides()
print("Total passes:", BusPass.total_passes)


