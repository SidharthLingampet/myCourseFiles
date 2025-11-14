st = " i love python programming "
print(st.title)
print(st.strip())
count=0
for i in st:
    if(i == "o"):
        count = count + 1
print(count)
st2 = "123abc"
print(st.isalpha())
a = "john"
b = 25
st3 = "My name is {} and I am {} years old."
print(st3.format("john", 25))
print(f"My name is {a} and I am {b} years old")
sentence = "Coding in python is fun"
print(sentence.replace("fun", "awesome"))
print(sentence.find("python"))
sentence = "Coding in Python is fun"
sum = 0
vowels = ['a', 'e', 'i', 'o', 'u']

for char in sentence.lower(): 
    if(char in vowels):
        sum += 1

print(f"There are {sum} vowels in this sentence")
string1 = "45554"

if(string1 == string1[::-1]):
    print("The string is a Palindrome")
else:
    print("The string is not a Palindrome")
