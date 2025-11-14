class Employee:
    company = "Apple"
    def getsalary(self):
        print(self) # self refers to the object created
        print("120000")
e1 = Employee()
e1.getsalary()
print(e1.company)
