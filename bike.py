from vehicle import Vehicle

# Child Class 2
class Bike(Vehicle):
    def __init__(self, brand, model, speed, type_bike):
        super().__init__(brand, model, speed)
        self.type_bike = type_bike

    def start(self):   # Method Overriding
        print(f"{self._brand} Bike is starting")

    def check_speed(self):
        if Vehicle.is_speed_safe(self._speed):
            print("Bike Speed is Safe ")
        else:
            print("Bike Speed is High ")