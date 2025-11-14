def greet(name):
    return f"Hello, {name}!"
print(greet("Alice")) # Output: Hello, Alice!
def add(a, b):
    return a + b
def greet(name="Guest"):
    return f"Hello, {name}!"
print(greet()) # Output: Hello, Guest!
def student(name, age):
    print(f"Name: {name}, Age: {age}")
student(age=20, name="Bob")

#lambda functions
# these functions are used to write a function in one line where parameters and return type are seperated by :
square = lambda x: x * x
print(square(4)) # Output: 16
numbers = [1, 2, 3, 4]
# map() applies the lambda function (x**2) to each element in the list
squared = list(map(lambda x: x**2, numbers))
print(squared)  # Output: [1, 4, 9, 16]
#  local and global variables
def sum(a, b):
    print("Hey I am summing ")
    c = a + b
    global z # Please modify global z
    z = 0 # This will refer to global z and not create a local variable
    return c 
    d = 0 # local variable

z = 3
d = 2
print(sum(3, 12))
print(z)
print(d)
# DOC STRINGS prints the text in '''_______'''
def sum(a, b): 
    '''This will sum two numbers'''
    c = a + b  
    return c

print(sum.__doc__)