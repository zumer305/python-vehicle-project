# Class Method Example
class VehicleCounter:
    count = 0

    @classmethod
    def increment(cls):
        cls.count += 1

    @classmethod
    def show_count(cls):
        print(f"Total Vehicles: {cls.count}")