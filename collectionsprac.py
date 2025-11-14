fruits = ["apple", "banana", "cherry"]
print(fruits[0])
fruits[1] = "orange"
print(fruits)
print(len(fruits))
numbers1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(numbers1[:3])
print(numbers1[-3:])
numbers = [5, 2, 9, 1, 7]
numbers.sort()
print(numbers)
'''
numbers = [5, 2, 9, 1, 7]
numbers.sort()       # sorts the list directly
print(numbers)


or 

numbers = [5, 2, 9, 1, 7]
sorted_numbers = sorted(numbers)
print(sorted_numbers)

'''
numbers.append(10)
print(numbers)
numbers.remove(2)
print(numbers)

names = ["Alice", "Bob", "Charlie"]
names.insert(1, "David")
print(names)

coordinates = (10, 20)
# coordinates[0] = 50 tuples and immutable
coordinates_list = list(coordinates)
coordinates_list[0] = 50
coordinates = tuple(coordinates_list)
print(coordinates)

my_set = {1, 2, 3, 3, 4}
print(my_set)
# no duplicate are printed
my_set.add(5)
my_set.remove(2)
print(4 in numbers)
print(my_set)

a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))

student = {"name": "John", "age": 20, "grade": "A"}
print(student["name"])
student["grade"] = "A+"
print(student)
student["city"] = "delhi"
print(student)
# Create a dictionary
friends = {
    "Amit": "9876543210",
    "Ravi": "9123456789",
    "Neha": "9988776655"
}

# 1. keys() → get all names
print(friends.keys())

# 2. values() → get all phone numbers
print(friends.values())

# 3. items() → loop over key-value pairs and print them
for name, number in friends.items():
    print(name, ":", number)

