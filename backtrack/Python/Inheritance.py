# 04/10/24
# Inheritance can be defined as the ability of a class to inherit the members of another class. The members of a class are the attributes(variables) and the methods of that class.
# Inheritance in programming are used for code reusability. There are two classes involved in inheritance
# 1. Parent class or super class or base class: The class being inherited from
# 2. Child class or sub class or Derived class: The class that inherits from another class.

class Person:
    def __init__(self, firstname, lastname, gender):
        self.firstname = firstname
        self.lastname = lastname
        self.gender = gender

    def printdetails(self):
        print(self.firstname, self.lastname, self.gender)

class Student(Person):
    pass

student1 = Student("Mike", "Olsen", "Male")
# You invoke a method by using an object

student1.printdetails()

# Create a class Employee(Employee_name, Age, Position, Gender)
# Create a subclass Staff that inherits the members of the Employee class and prints the staff details.



class Employee:
    def __init__(self, emp_name, emp_age, emp_gender, emp_position):
        self.emp_name = emp_name
        self.emp_age = emp_age
        self.emp_gender = emp_gender
        self.emp_position = emp_position

    def printdetails(self):
        print(self.emp_name, self.emp_age, self.emp_gender, self.emp_position)

class Staff(Employee):
    pass

staff1 = Employee("John", "24", "Male", "Manager")

staff1.printdetails()

#  Method or class overriding is the ability of a subclass to override the members of a superclass

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def car_details(self):
        return f"{self.brand} {self.model}'s details"
    
class Car(Vehicle):
    def __init__(self, brand, model, fuel_type):
        super().__init__(brand, model)
        self.fuel_type = fuel_type

    def car_info(self):
        return f"{self.car_details()} and runs on {self.fuel_type}"



car1 = Car("Toyota", "Corolla", "Petrol")
print(car1.car_info()) 

