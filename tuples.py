# tuples are immutable and they are used because they are fast than list and a change cannot be made
# they can be also used as dictionary keys
a = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(a[1])
# this throws an exception because tuples are immutable
# a[3] = 342
# inorder to create a tuple with a single elemtn a comma is required after the first element
b = (1, )
# tuple unpacking
tup = (1, 2, 4)
a, b, c = tup
print(a, b, c)
# tuple mathods
print(tup.count(1))
print(tup.index(2))