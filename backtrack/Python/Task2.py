print("---------Classwork 2---------")

class Employee:
    def __init__(self, emp_name, emp_age, emp_position):
        self.emp_name = emp_name
        self.emp_age = emp_age
        self.emp_gender = emp_gender
        self.emp_position = emp_position

    def emp_details(self):
        return f"{self.emp_name} {self.emp_age} {self.emp_gender} {self.emp_position}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_name, emp_age, emp_position, salary):
         super().__init__(emp_name, emp_age, emp_position)
         self.salary = salary

    def FTE_details(self):
        return f"{self.emp_details()} {self.salary}"

class PartTimeEmployee(Employee):
    def __init__(self, emp_name, emp_age, emp_position, hourly_rate):
         super().__init__(emp_name, emp_age, emp_position)
         self.hourly_rate = hourly_rate

    def PTE_details(self):
        return f"{self.emp_details()} {self.hourly_rate}"




Full_emp = Employee("John", "24", "Male", "Manager", "$3000")
print(Full_emp.FTE_details())

Part_emp = Employee("John", "24", "Male", "Manager", "$40/hr")
print(Part_emp.PTE_details())