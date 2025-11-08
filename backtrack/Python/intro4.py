students = []

# function to add a student 

def add_student(name, age, matric_no):
    student = {
        "name" : name,
        "age" : age,
        "matric_no" : matric_no,

    }
    students.append(student)
    print(f"Student{name} has been added successfully. \n") # \n makes the next line after this to be on a new line.

    # Function to list all students

def list_students():
    if students:
        print("List of students: ")
        for student in students:
           print(f"Matriculation No: {student['matric_no']}, Student Name:{student['name']}, Student Age: {student['age']}")


def update_student(matric_no, name = None, age = None):
    for student in students:
        if student['matric_no'] == matric_no:
            if name:
                student['name'] = name
            if age:
                student['age'] = age
            print(f"Student with matric_no, {matric_no} has been updated successfully")
            return
        print(f"Student with matric_no, {matric_no} not found. \n")

def delete_item(matric_no):
    for i, student in enumerate(students):
        if student['matric_no'] == matric_no:
            del students[i]
            print(f"Student with Matric NO {matric_no} has been deleted successfully. \n")
            return
    print(f"Student with Matric No {matric_no} not found. \n")
         
        


def menu():
    while True:
        print("1. Add Student")
        print("2. List Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit Program")
        choice = input ("Enter your choice: ")

        if choice == '1':
            name = input ("Enter student name: ")
            age = input ("Enter student age: ")
            matric_no = input('Enter matriculation number: ')

            add_student(name, age, matric_no)
        elif choice == '2':
            list_students()

        elif choice == '3':
            matric_no = input("Enter the matriculation number: ")
            name = input("Enter new student name (leave blank to skip): ")
            age = input("Enter the new student age (leave blank to skip): ")
            update_student(matric_no, name if name else None, age if age else None)

        elif choice == '4':
            matric_no = input("Enter student matriculation number to delete:")
            delete_item(matric_no)

        else:
            print("Exiting the program. Goodbye!")
            break

if __name__ == "__main__":
    menu()
        
