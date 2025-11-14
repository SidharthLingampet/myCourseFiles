class employee:
    def __init__(self, name, sal):
        self.name = name
        self.sal = sal
    def __str__(self):
        return f"{self.name} is the name and the salary is {self.sal}"
    def __repr__(self):
        return f"{self.name} is the name and the salary is {self.sal}"
    # the repr also does the same thing but sometimes used for developers and both str and repr 
    # are used to print something
    # or we can create a own dundder 
    def __len__(self):
        return len(self.name)
    
e = employee("mike", 23342)
print(str(e))
print(len(e))

class vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return vector((self.x + other.x), (self.y + other.y))
    def __sub__(self, other):
        return vector((self.x - other.x), (self.y - other.y))
    def __mul__(self, other):
        return vector((self.x * other.x), (self.y * other.y))
    def __div__(self, other):
        return vector((self.x / other.x), (self.y / other.y))
    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
v1 = vector(1, 2)
v2 = vector(8, 10)
v = v1 + v2
print(v) # or
print(str(v))
        


