class point:
    def __init__(self, x, y):
        pass
        self.x = x
        self.y = y
    def sum(self, p):
        return point((self.x + p.x), (self.y + p.y))
    def printpoint(self):
        print(f"The x is {self.x} and y coordinate is {self.y}")
    def __add__(self, p):
        return point((self.x + p.x), (self.y + p.y))

p1 = point(1, 2)
p2 = point(9, 10)
# p = p1.sum(p2)
p = p1 + p2 # this can be runned by creating an add function or else it will not run
p.printpoint()
        