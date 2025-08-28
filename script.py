# Assignment 1: Design Your Own Class!
# Superhero class with attributes, methods, encapsulation, and inheritance

class Superhero:
    def __init__(self, name, power, secret_identity):
        self.name = name                      # Public attribute: superhero name
        self.power = power                    # Public attribute: superhero power
        self.__secret_identity = secret_identity  # Private attribute: secret identity

    def reveal_identity(self):
        # Method to reveal the secret identity
        return f"{self.name}'s secret identity is {self.__secret_identity}"

    def use_power(self):
        # Method to use the superhero's power
        print(f"{self.name} uses {self.power}!")

# FlyingSuperhero inherits from Superhero
class FlyingSuperhero(Superhero):
    def __init__(self, name, power, secret_identity, flight_speed):
        super().__init__(name, power, secret_identity)
        self.flight_speed = flight_speed      # Additional attribute for flying superheroes

    def use_power(self):
        # Overridden method to use flying power
        print(f"{self.name} flies at {self.flight_speed} km/h using {self.power}!")

# Example usage of Superhero classes
if __name__ == "__main__":
    hero1 = Superhero("Shadow", "Invisibility", "Alex Night")
    hero2 = FlyingSuperhero("Skybolt", "Lightning", "Sam Storm", 800)

    hero1.use_power()                        # Output: Shadow uses Invisibility!
    print(hero1.reveal_identity())           # Output: Shadow's secret identity is Alex Night
    hero2.use_power()                        # Output: Skybolt flies at 800 km/h using Lightning!
    print(hero2.reveal_identity())           # Output: Skybolt's secret identity is Sam Storm

    print("\n--- Polymorphism Challenge ---\n")

    # Activity 2: Polymorphism Challenge!
    # Base class for vehicles
    class Vehicle:
        def move(self):
            # Generic move method
            print("Vehicle is moving.")

    # Car class inherits from Vehicle
    class Car(Vehicle):
        def move(self):
            # Specific move method for cars
            print("Driving 🚗")

    # Plane class inherits from Vehicle
    class Plane(Vehicle):
        def move(self):
            # Specific move method for planes
            print("Flying ✈️")

    # Boat class inherits from Vehicle
    class Boat(Vehicle):
        def move(self):
            # Specific move method for boats
            print("Sailing 🚤")

    # Create a list of vehicles
    vehicles = [Car(), Plane(), Boat()]
    # Demonstrate polymorphism: each vehicle moves differently
    for v in vehicles:
        v.move()