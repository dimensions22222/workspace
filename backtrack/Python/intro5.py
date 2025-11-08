# Arrays in python are list of tiesm of the same type 

import array as arr

numbers = arr.array('i', [1,2,3,4,5])
print(numbers)
# printing the first element
print(numbers[0])
numbers.append(10)
print(numbers)
numbers.remove(4)
# printing the array
print(numbers)
print(len(numbers))

for number in numbers:
    print(number)

# Classes in python are the blueprint of an object. They are used to create objects in programming

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
person1 = Person('Abraham', 20)
person2 = Person('John', 30)
print(person1.name)
print(person1.age)
print(person2.name)
print(person2.age)

