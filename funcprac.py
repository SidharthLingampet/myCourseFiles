def greet():
    print("Hello , Python Learner")
greet()
def square(num):
    return num * num
a = square(2)
print(a)
def name(fname, lname):
    return fname+" "+lname
fullname = name("franklin" ,"james")
print((fullname))
addition = lambda x1, x2 : x1 + x2
print(addition(10, 10))
numbers = [1, 2, 3, 4, 5]
sq = list(map(lambda x : x*x , numbers))
print(sq)
def fac(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n*fac(n - 1)
print(fac(5))
def sumofdigits(n):
    if n == 0:
        return 0
    else:
        return n % 10 + sumofdigits(n//10)
print(sumofdigits(39857))
import math
print(math.sqrt(144))
print(math.sin(math.radians(90)))
# import requests
# a = request.get("https://api.github.com")
# prit(a.json)
def mul(a , b):
    return a*b
    '''this return multiplication of two numbers'''
print(mul(1, 2))
help(mul)
