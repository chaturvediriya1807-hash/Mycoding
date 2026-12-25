class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

e1 = Employee("Riya", 30000)
e2 = Employee("Raj",25000)
e1.display()
e2.display()