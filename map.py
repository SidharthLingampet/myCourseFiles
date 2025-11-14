l = [1, 2, 3, 4, 5, 6, 7, 8]

def func(x):
    return x * x
# basically the map here is used to perform function func
# on every element in the list
new = list(map(func, l))
# can be also written as
new = list(map(lambda x : x*x, l))
print(new)
l1 = [1, 2 ,13, 21, 4, 2, 45,33, 45, 2]
def is_greater(a):
    if(a > 10):
        return True
    else:
        return False
# filter filters out the element according to the function used
new1 = list(filter(is_greater,l1))
# can be written as 
new1 = list(filter(lambda x : x>9, l1))
print(new1)