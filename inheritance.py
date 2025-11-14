class animal:
    location = "America"
    def sound(self):
        print("Sound of an animal")
class dog(animal): # the class is extended in this way
    def sound(self):
        print("woof!!")
        super().sound() # super() can be used to access parent class methods in child class

a = dog()
a.sound()