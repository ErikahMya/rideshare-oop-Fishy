from base_ride import Ride


class RideDispatcher:
    def process_ride_queue(self, ride_list):
        total_revenue = 0

        for ride in ride_list:
            assert isinstance(ride, Ride), "ride_list must contain Ride instances"
            ride.start_ride()
            total_revenue += ride.calculate_fare()
            ride.complete_ride()

        return total_revenue
