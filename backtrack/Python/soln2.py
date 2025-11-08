class Employee:
    def __init__(self, name, age, position):
        self.name = name
        self.age = age
        self.position = position

    def display_info(self):
        return f"Name: {self.name}, Age{self.age}, POsition: {self.position}"

class FullTimeEmployee(Employee):
    def __init__(self, name, age, position, salary):
        super().__init__(name, age, position)
        self.salary = salary

    def calculate_monthly_payment(self):
        return f"Monthly Salary:{self.salary/12:2f}"


class PartTimeEmployee(Employee):
    def __init__(self, name, age, position,hourly_rate, hours_worked):
        super().__init__(name, age, position)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_monthly_payment(self):
        return f"Monthly Payment: {self.hourly_rate * self.hours_worked:.2f}"

    def get_employee_details():
        employee_type = input("Enter Employee Type(full-time/part-time): ").strip().lower()

        name = input("Enter employee name: ")
        age = int(input("Enter employee age: "))
        position = input("Enter employee position: ")

        if employee_type == "full-time":
            salary = float(input("Enter annual salary: "))
            full_time_employee = FullTimeEmployee(name, age, position, salary)
            print(full_time_employee.display_info())
            print(full_time_employee.calculate_monthly_payment())

        elif employee_type == "part-time":
            hourly_rate = float(input("Enter hourly rate: "))
            hours_worked = int(input("Enter hours worked in a month: "))

            part_time_employee = PartTimeEmployee(name, age, position, hourly_rate, hours_worked)

            print(part_time_employee.display_info())
            print(part_time_employee.calculate_monthly_payment())

        else:
            print("Invalid employee type. Please enter full-time or part-time.")


    get_employee_details()