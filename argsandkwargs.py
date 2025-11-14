def sum(*args):
    total = 0
    for i in args:
        total += i
    return total
# by using args we can pass multiple arguments to the function and 
# the args can be used as iterations
# the args will convert the arguments to tuple
print(sum(1, 2, 3, 4,5 , 6, 7, 8, 9, 10))

def marks(**kwargs):
    for item in kwargs:
        print(f"the marks of {item} is {kwargs[item]}")
# kwargs will convert the arguments into dictionary
marks(mike = 90, jack = 95)

def func(*args, **kwargs): # first *args only needed to be passed
    print(args)
    print(kwargs)

func(1, 2, mike = 10, king = 12)



