# Decorator example
def decorator(func):
    def wrapper():
        func()
    return wrapper

@decorator
def say_hello():
    print("hello")

say_hello()   # Output: hello

from time import time

def timer(func):
    def wrapper(n):
        t1 = time()
        result = func(n)
        t2 = time()
        print(t2 - t1)
        return result
    return wrapper

@timer
def sum_1m(n):
    sum = 0
    for i in range(1, n+1):
        sum += i
    return sum 

a = sum_1m(1000000) 
print(a)


# Employee class
class Employee:
    def __init__(self, salary=0):
        self._salary = salary  # private attribute

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, sal):
        if sal < 0:
            print("Invalid salary! Cannot be negative.")
        else:
            self._salary = sal

# Create object
e = Employee(5000)
print("Initial Salary:", e.salary)

# Test with valid salary
e.salary = 7000
print("Updated Salary:", e.salary)

# Test with invalid salary
e.salary = -2000
print("After invalid update:", e.salary)

class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b
    @classmethod
    def description(cls):
        print("This is a utility class for math operations")
a = MathUtils()
print(a.add(1, 2))
a.description()

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def __str__(self):
        return f"{self.title} by {self.author}"
    def __len__(self):
        return len(self.title)
b = Book("title", "someone")
print(str(b))
print(len(b))

# try:
#     c = int(input("Enter a number :"))
# except ValueError:
#     print("it is a value error")

#     d = 100/c
# except ZeroDivisionError:
#     print("Do not enter zero")




class NegativeNumberError(Exception):
    pass

try:
    num = int(input("Enter a number: "))

    if num<0:
        raise NegativeNumberError("Number cannnot be negative")
    
    result = 45/num 
    print(f"The result is {result}")

except ValueError:
    print("Error: Please enter a proper number")

except ZeroDivisionError:
    print("Error: Cannot divide by 0")

except NegativeNumberError as e:
    print(f"Error: {e}")



l = [1, 2, 3, 4, 5]
def cube(x):
    return x*x*x
new = list(map(cube, l))
print(new)
new1 = list(filter(lambda x : x > 1, l))
print(new1)
from functools import reduce
new2 = reduce(lambda x1,x2 : x1 * x2, l)
print(new2)

while(a:=input("Enter the input : ")):
    print(a)
    if(a == "quit"):
        break

words = ["python", "rocks", "ai"]
lengths = [length for word in words if (length := len(word)) >= 4]
print(lengths)





        
