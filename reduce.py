from functools import reduce
def sum(a, b):
    return a + b
l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# it reduces as 
#   [3, 3, 4, 5, 6, 7, 8, 9, 10]
#   [6, 4, 5, 6, 7, 8, 9, 10]
# which is basically reduces and gives the oupu according to the
# operation we have performed
new = reduce(sum, l)
print(new)