print("<--- Task --->")

name = input("What is your name?: ")
age = int(input("What is your age?: "))
height = int(input("What is your height in meters?: "))

print("Hello", name ,"!. You are", age , "years old and", height , "meters tall.")



fruits = ["Apple", "Orange", "Kiwi", "Lemon", "Watermelon"]
for fruit in fruits:
    print(fruit)

newfruit = input("Input the name of a fruit: ")
if fruits != newfruit:
    fruits.append(newfruit)
    print(fruits)
else:
    print(newfruit ,"is already in the list.")

dictionary = {
    "John": 50,
    "Mary": 78,
    "Isaac": 97
}

studname = input("Student's Name: ")
studscore = int(input("Student's Score: "))

dictionary[studname] = studscore
print(dictionary)


score = int(input("Exam Score:"))
if score > 89:
    print("Grade: A")
elif score > 79 and score < 90:
    print("Grade: B")
elif score > 69 and score < 80:
    print("Grade: C")
elif score > 59 and score < 70:
    print("Grade: D")
elif score < 60:
    print("Grade: F")


i = 1
for i in range(10):
    print(i)

count = 10
while count > 0:
    print(count)
    count -= 1