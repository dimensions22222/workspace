# Loops are used for executing repeated tasks. Loops in python allowws you to execute block of code repeatedly based on the condition.
# There are two types of loops in python;
# 1. For Loop: The for loop is used for iterating over a sequence or a list
# 2. While loop: The while loop repeats as long as a condition is True

students = ["Alice", "Jacob", "Malik", "Johnson"]

for student in students:
    print(student)

for i in range(10):
    print(i)

word = "Programming"

for letter in word:
    print(letter)

count = 1

while count < 11:
    print(count)
    # decrement the count by 1
    count += 1

    # Functions in python are reusable independent block of code which only runs when it is called. Any function declared in python must be called.

def message():
      print("Welcome to the world of programming")

message()

def add_numbers():
    num1 = 10
    num2 = 20
    add = num1 + num2
    print("Addition of two numbers is", add)

def sub_numbers():
    num1 = 20
    num2 = 10
    sub = num1 - num2
    print("Subtraction of two numbers is", sub)

def mult_numbers():
    num1 = 7
    num2 = 5
    mult = num1 * num2
    print("Multiplication of two numbers is", mult)

def div_numbers():
    num1 = 14
    num2 = 2
    div = num1 / num2
    print("Division fof two numbers is", div)

add_numbers()
sub_numbers()
mult_numbers()
div_numbers()

# Parameters are place holder for values in function

def addNum(a , b):
    return a + b

result = addNum(10 , 20)

print("Sum of the addition ", result)
