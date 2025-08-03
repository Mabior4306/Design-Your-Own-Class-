# Base class
class Superhero:
    def __init__(self, name, power, level):
        self.name = name
        self.power = power
        self.level = level

    def show_details(self):
        print(f"{self.name} has the power of {self.power} at level {self.level}.")

    def fight(self):
        print(f"{self.name} is fighting using {self.power}!")

# Subclass using inheritance (for polymorphism or encapsulation)
class FlyingHero(Superhero):
    def __init__(self, name, power, level, flight_speed):
        super().__init__(name, power, level)
        self.flight_speed = flight_speed

    def show_details(self):
        # Polymorphism: overriding parent method
        print(f"{self.name} flies at {self.flight_speed} km/h and has {self.power} power.")

    def fly(self):
        print(f"{self.name} is flying through the sky! ✈️")

# Create objects
hero1 = Superhero("Blaze", "Fireball", 5)
hero2 = FlyingHero("SkyWing", "Wind Slash", 7, 900)

# Use methods
hero1.show_details()
hero1.fight()
hero2.show_details()
hero2.fight()
hero2.fly()
