class Employee:
    company = "lenovo" # this is class attributes
    def __init__(self, name, sal, years, company):
        pass # this is a constructor
        # these are the paramaters created with the same name refering to the objact created
        self.name = name
        self.sal = sal
        self.years = years
        self.company = company
    def getsal(self):
        print(self.sal)
    def printinfo(self):
        print(f"The name is {self.name} and salary is {self.sal} and no of working years is {self.years}")

e1 = Employee("Tim", 25897904, 10, "BMW")
e1.getsal()
e1.printinfo()
print(e1.company) # will always print instance attribute
print(Employee.company) # this will print a class attribute