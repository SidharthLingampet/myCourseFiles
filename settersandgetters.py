class Empployee:
    def __init__(self, name):
        pass
        self.name = name
    @property
    def first_name(self):
        l = self.name.split(" ")
        return l[0] # second executes and returns Tim to the below funtion because of we have used this as not as a function but it used as attribute
    # and then the firt is gone to below function and the self.name is changed
    @first_name.setter
    def first_name(self, first):
        l = self.name.split(" ") # first executes
        self.name = f"{first} {l[1]}"


e = Empployee("Tom holland")
e.first_name = "Tim"
print(e.name)


class Circle:
    def __init__(self, radius):
        self._radius = radius  # underscore → internal variable

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, r):
        if r <= 0:
            raise ValueError("Radius must be positive")
        self._radius = r

    @property
    def area(self):
        return 3.14159 * self._radius ** 2

    @property
    def circumference(self):
        return 2 * 3.14159 * self._radius


c = Circle(5)
print("Radius:", c.radius)
print("Area:", c.area)
print("Circumference:", c.circumference)

c.radius = 10  # uses setter
print("Updated area:", c.area)
