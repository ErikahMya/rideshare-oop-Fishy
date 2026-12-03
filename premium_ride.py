from base_ride import Ride

class PremiumRide(Ride):
    def __init__(self, distance_km, snack):
        super().__init__(distance_km)
        self.__base_rate = 15.00
        self.complimentary_snack = snack

    def calculate_fare(self):
        return self.__base_rate + (self.distance_km * 3.00)

    def start_ride(self):
        print(f"Starting premium ride for {self.distance_km} km.")

    def complete_ride(self):
        print("VIP RECEIPT")
        print(f"Fare: Php {self.calculate_fare():.2f}")
        print(f"Complimentary Snack: {self.complimentary_snack}")
