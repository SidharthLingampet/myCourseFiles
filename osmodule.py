import os
# basically os module is used to get the information or something about the operating system 
# whether it is files or anything
# we use this command to get list of all the files in dir
a = os.listdir("dir")
print(a)
# to get the current directory
print(os.getcwd())
# checks if the directory exists
print(os.path.exists("dir"))
# to delete the file
# os.remove("sample.txt")

