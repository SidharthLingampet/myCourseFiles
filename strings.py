string = "Awesome means cool and good one {}"
a = "michael"
print(string.format(a))
# this helps you to place a string inside {}
# and can be done directly by f string
print(f"{a} hello")
text = "Python"
print(text[0]) # Output: P
print(text[1]) # Output: y
print(text[-1]) # Output: n (last character)
print(text[-2]) # Output: o
text = "Hello, Python!"
print(text[0:5]) # Output: Hello
print(text[:5]) # Output: Hello (same as text[0:5])
print(text[7:]) # Output: Python! (from index 7 to end)
print(text[::2]) # Output: Hlo Pto!
print(text[-6:-1]) # Output: ython (negative indexing)
text = "Python Programming"
print(text[::2]) # Output: Pto rgamn
print(text[::-1]) # Output: gnimmargorP nohtyP (reverses string)
text = "Welcome to Python!"
print(text[:7]) # Output: Welcome
print(text[-7:]) # Output: Python!
print(text[3:-3]) # Output: come to Pyt
text = "hello world"
print(text.upper()) # Output: "HELLO WORLD"
print(text.lower()) # Output: "hello world"
print(text.title()) # Output: "Hello World"
print(text.capitalize()) # Output: "Hello world"
text = " hello world "
print(text.strip()) # Output: "hello world"
print(text.lstrip()) # Output: "hello world "
print(text.rstrip()) # Output: " hello world"
text = "Python is fun"
print(text.find("is")) # Output: 7
print(text.replace("fun", "awesome")) # Output: "Python is awesome"
text = "apple,banana,orange"
fruits = text.split(",")
print(fruits) # Output: ['apple', 'banana', 'orange']
new_text = " - ".join(fruits)
print(new_text) # Output: "apple - banana - orange"
#isalpha isnum isdigit isspace is also used to find the variable has a datatype of single or combination




