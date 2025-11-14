# decorators are used for easier function reusability and cleaner funtion modification
# normally decorators are used to put something at start or end , it includes wrapper function which is crrated by decorator
# the function is being created and the func is executed and also the function is being retured
def decorator(func):
    def wrapper():
        print("Now function is being to be executed...")
        func()
        print("The function has been executed")
    return wrapper
@decorator
def sayhello():
    print("Hello")
sayhello()
# there is no need to write this below part if we mention @decorator about the func which is being passed to decorator
# f = decorator(sayhello)
# f()
# decorators with arguments
# now here repreat is a function with decorators to execute reoeatedly
def repeat(n):
    # now here is the decorator code
    def decorator(func):
        def wrapper(a):
            for i in range(n):
                func(a)
        return wrapper
    return decorator
@repeat(10)

def hello(name):
    print(f"Hello {name}")
hello("mike")
