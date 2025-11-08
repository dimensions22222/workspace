class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        return "generic sound"

class Dog(Animal):
    def __init__(self, name):
        self.name = name
        
    def make_sound(self):
        return "Bark"

class Cat(Animal):
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        return "Meow"

class Cow(Animal):
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        return "Moo"


def main():
    animals = [Dog("Buddy"), Cat("Whiskers"), Cow("Bessie")]

    for animal in animals:

        print(f"{animal.name} makes the sound: {animal.make_sound()}")

if __name__ == "__main__":
    main(
        
    )
