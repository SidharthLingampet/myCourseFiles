s = {"apple", "banana", "mango"}
print(s, type(s))
# these shows an error because sets are unordered , and unique collections and with no duplicates
# print(s[1]) # cannot be done
# set methods
set = {1 , 2}
set.add(10)
print(set)
set.remove(10)
print(set)
set.discard(32847) # does not through an error(key error) is element is not present in the set
set.pop() # removes random element from the set
print(set)
c = s.union(set) # union function
print(c)
d = s.intersection(set)
print(d)
e = s.difference(set)
print(e)