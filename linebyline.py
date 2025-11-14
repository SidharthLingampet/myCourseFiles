f  = open("file1.txt", "r")
for line in f:
    print(line)
    # to read the file line by line

f.close()

# f1 = open("file1.txt", "r")
# content = f1.read()
# print(content)
# f1.close()

# if we use this no need to close the file
with open("file1.txt", "r") as f1:
    content = f1.read()
    print(content)