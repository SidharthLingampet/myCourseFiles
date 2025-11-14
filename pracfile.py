# with open("fun.txt", "w") as f:
#     f.write("learning python is fun")

# with open("notes.txt", "r") as f:
#     content = f.read()
# print(content)

# with open("notes.txt", "a") as f:
#     f.write("\nhello this is appending in files")
# with open("notes.txt", 'r') as f1:
#     content = f1.readline()
#     # or for line in f1.readlines() print(line)
# print(content)
# import os
# print(os.getcwd())
# # to print all the files in the directory
# print(os.listdir())

# importing sys module for command line input values
import sys
# string is the form of search
def searchword(word, string):
    return string.count(word)
# will run when file is directly runned
if __name__ == "__main__":
    filename = sys.argv[1]
    word = sys.argv[2]
    with open(filename) as f:
        string = f.read()
        n = searchword(word, string)
        print(n)