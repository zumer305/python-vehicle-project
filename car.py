from vehicle import Vehicle

# Child Class 1
class Car(Vehicle):
    def __init__(self, brand, model, speed, doors):
        super().__init__(brand, model, speed)
        self.doors = doors

    def start(self):   # Method Overriding (Polymorphism) means child class ka methd call krna
        print(f"{self._brand} Car is starting")

    def check_speed(self):
        if Vehicle.is_speed_safe(self._speed):
            print("Car Speed is Safe ")
        else:
            print("Car Speed is High ")
