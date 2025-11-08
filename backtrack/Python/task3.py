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


# animal = [Dog("Buddy"), Cat("Whiskers"), Cow("Bessie")]

dog1 = Dog("Buddy")
cat1 = Cat("Whiskers")
cow1 = Cow("Bessie")

for x in (Dog, Cat, Cow):
    x.make_sound(Dog)

# print(f"{animal.name} makes the sound: {animal.make_sound()}")