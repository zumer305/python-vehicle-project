# Concepts Covered:
# Inheritance
# Polymorphism
# Encapsulation
# Abstraction
# Method Overriding
# Class & Static Methods


from abc import ABC, abstractmethod

# Abstract Base Class
class Vehicle(ABC):
    def __init__(self, brand, model, speed):
        self._brand = brand              # Encapsulation
        self._model = model
        self._speed = speed

    @abstractmethod
    def start(self):
        pass

    def show_info(self):
        print(f"{self._brand} {self._model} | Speed: {self._speed}")

    @staticmethod
    def vehicle_type():
        return "Transport Vehicle"

    @staticmethod
    def is_speed_safe(speed):   #  Static Method Added means jo class ka attributes change na kry
        return speed <= 120
