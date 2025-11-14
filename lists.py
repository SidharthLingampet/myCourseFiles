#lists are a collection of various datatypes
marks = [12, 23, 34, 45, 56, 67, 78 , 89, 90]
# or
list = [90, "alice" , True, 100.0]

print(marks)
print(list)
n = [12, 5, 6, 7, 56]
n.append(23)
print(n)
n.sort()
print(n)
print(n.count(23))
a = n.copy()
print(a)
# a.clear used to remove all elements in the list
n.extend(a)
print(n)
#list comprehensions
table = [ 5*i for i in range(1, 11)]
'''
in place of 
a = 5
table = []
for i in range:
    table = a * i
'''
print(table)