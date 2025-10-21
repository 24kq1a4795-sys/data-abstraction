from abc import ABC, abstractmethod

# Abstract class
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        """Start the vehicle's engine"""
        pass

    @abstractmethod
    def stop_engine(self):
        """Stop the vehicle's engine"""
        pass

    # Concrete method
    def fuel_status(self):
        print("Fuel level is sufficient.")

# Concrete subclass
class Car(Vehicle):
    def start_engine(self):
        print("Car engine started.")

    def stop_engine(self):
        print("Car engine stopped.")

# Another subclass
class Bike(Vehicle):
    def start_engine(self):
        print("Bike engine started.")

    def stop_engine(self):
        print("Bike engine stopped.")

# Usage
try:
    v = Vehicle()  # ❌ Will raise error: Can't instantiate abstract class
except TypeError as e:
    print(e)

my_car = Car()
my_car.start_engine()
my_car.fuel_status()
my_car.stop_engine()

my_bike = Bike()
my_bike.start_engine()
my_bike.stop_engine()
