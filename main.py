from standard_ride import StandardRide
from premium_ride import PremiumRide
from dispatcher import RideDispatcher


standard1 = StandardRide(10)
standard2 = StandardRide(5)


premium1 = PremiumRide(15, "Fries")
premium2 = PremiumRide(20, "Burger")

friday_night_queue = [
    standard1,
    premium1,
    standard2,
    premium2
]

dispatcher = RideDispatcher()

dispatcher.process_ride_queue(friday_night_queue)