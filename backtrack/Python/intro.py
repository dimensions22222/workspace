# Python is an interpreted server side programming language used for building dynamic and interactive web appplications. The python programming language can be used for building various applications like game applications, it can also be used in data science and data analysis to filter data. 

print("My first python program")
print("Emmanuel")
print("Coker")


firstname = "Emmanuel"
lastname = "Coker" 
fullname = firstname + lastname

print(fullname)

number1 = 20
print(number1)

num_1 = 20
num_2 = 30
sum = num_1 + num_2
print("The addition of the two numbers is",sum)

# Numeric datatypes: These are integers (whole numbers) both positive and negative
# Float: These are decimal values
# String: These are collection of characters
# List: These are collections of items that hold mix data types
# Boolean: True or False
# Tuples: These are similsr to lists but are immutable
# Sets: These are unordered collection of unique elements
# Dictionary: This is a collection of unique elements

Fruits = ["Apple", "Banana", "Cherry", "Mangoes"]
print(Fruits[3])


Fruits[0] = "Pineapple"
print(Fruits)


Fruits.append("Orange")
print(Fruits)
Fruits.insert(0, "Carrots")
print(Fruits)

products1 = ["Iphone", "Samsung Galaxy", "Tecno Spark"]
products2 = ["Infinix", "Laptop", "Projector"]
products1.extend(products2)
print(products1)

# Adding an item to a list, we can use two different methods
# Append method: This is used to add an item to the end of the list
# Insert method: Is used to add an item to a specific position in the list
# Extend: This is used for extending a list by combining two or more lists together
# Deleting an item:
#   The remove method removes a specified item
#   The pop method is used for removing an item based on the item's position or index

products1.remove("Iphone")

products1.pop(0)
print(products1)


# How to sort your list: The sort method returns a sorted list alphabetically.
print("Welcome to python programming")

products = ["Shampoo", "Conditioner", "Hair Gel", "Hair Oil"]

products.sort()

print("Sorted product list:", products)

# The reverse method is used for rerversign the order of a list

products.reverse()
print("Reversed product lists:", products)

 # The coutn method is used for counting the occurence of an item in a list

products.append("Shampoo")
count_number = products.count("Shampoo")
print("Count of Shampoo:", count_number)

for product in products:
    print(product)

# Tupples unlike lists are not modifyable i.e items cannot be added or removed
electronics = ("Samsung TV" ,"Sony Home Theatre", "Panasonic Projector")
print(electronics)
print(len(electronics))

# Sets can also be used for listing or storing a collection of items but each item in a set must be unique. They are unordered unlike list and tupples which are ordered

foods = {"Rice", "Beans", "Spaghetti"}
for food in foods:
    print(food)

# Dictionary: DIctionaries just like a list are used for storing items in key aand value pairs

car = {
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2020
}

print(car)
x = car["model"]
print(x)

car["color"] = "White"
print(car)

car["model"] = "Camry"
print(car)

# There are two ways to remove an item from a dictionary: 

car.pop("model")
print(car)

# The popitem method will remove the last inserted item in the list collection

car.popitem()
print(car)

# Conditional statements are decision making statements that allow you to execute certain blocks of code based on whether the condition is true or false.

num1 = 100
num2 = 10
if num1 > num2:
    print("First number is greater than the second number")
elif num1 == num2:
    print("First number is equal to the second number")
else:
    print("Second number is greater than first number")




student_name = input("Enter the student's name: ")
grade = int(input("Enter the student's grade: "))

if grade >= 50:
    # A formatted string in python is used for passing a variable into a string
    print(f"{student_name} has passed with a grade of {grade}")
    if grade >= 90:
        print("Performance: Excellent")
    
    elif grade >= 75:
        print("Excellent Performance")
    elif grade >= 60:
        print("Average Performance")


# The program will prompt users for their name, age and check if they are citizens of Nigeria. If the age is greater or equals to 18 and if the user is a citizen of Nigeria, it should display user's name is eligible to vote, else display you must be a citizen of nigeria and 18 years to be eligible to vote.

name = input("What is your name?: ")
age = int(input("Enter your age: "))
Ntlty = input("Nationality: ").strip().lower()

if age >= 18 and Ntlty == "nigeria":
    print(f"{name} is eligible to vote")
else:
    print("You must be a citizen of Nigeria and 18 years to be eligible to vote")





