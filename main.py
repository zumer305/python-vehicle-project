from car import Car
from bike import Bike
from counter import VehicleCounter
from vehicle import Vehicle

# Main Program
car1 = Car("Toyota", "Corolla", 180, 4)
bike1 = Bike("Honda", "CD70", 100, "Street")

# Start vehicles (Polymorphism)
car1.start()
bike1.start()

# Show info
car1.show_info()
bike1.show_info()

# Check speed (Static method usage)
car1.check_speed()
bike1.check_speed()

# Count vehicles (Class method means change krna class ka attributes cls not self)
VehicleCounter.increment()
VehicleCounter.increment()
VehicleCounter.show_count()

# Static method call
print(Vehicle.vehicle_type())