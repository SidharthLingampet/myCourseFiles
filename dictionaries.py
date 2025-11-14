marks = {"alice" : 80, "henry" : 98}
print(marks)
print(type(marks))
print(marks["alice"])
# dictionary methods
marks["alice"] = 85
print(marks)
# TO PRINT KEYS left side ones
print(marks.keys())
# rights side are values
print(marks.values())
# pop to remove a key and clear is used to remove all the keys in the dictionary along with values
marks.clear()
print(marks)
# The setdefault() method in Python is used with dictionaries to get the value of a key if it exists, and insert the key with a specified default value if it doesn’t.
# The default value remains same and did not change
marks.setdefault(int(85))
print(marks)
# cannot use list as a dictionary key but tuple can be used
# string comprehension
table = {i: 5*i for i in range(1, 11)}
print(table)