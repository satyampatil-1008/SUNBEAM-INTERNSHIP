#Create a class Employee with name and salary.
#Create a class Company that stores multiple employees.Add a method to display all employee details.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Company(Employee):
    def __init__(self):
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)

    def display(self):
        for emp in self.employees:
            print("Name:", emp.name)
            print("Salary:", emp.salary)

e1 = Employee("Rahul", 25000)
e2 = Employee("Amit", 30000)
e3 = Employee("Priya", 35000)
c = Company()

c.add_employee(e1)
c.add_employee(e2)
c.add_employee(e3)
c.display()