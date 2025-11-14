def sum(*args):
    total = 0
    for i in args:
        total += i
    return total
# by using args we can pass multiple arguments to the function and 
# the args can be used as iterations
print(sum(1, 2, 3, 4,5 , 6, 7, 8, 9, 10))