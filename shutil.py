import shutil
# this basically removes all the files in the directory
# shutil.rmtree("dir")
# this basically copies all the content from one file to another
shutil.copy("sample1.txt", "sample2.txt")
# to move the file to the destination
shutil.move("sample2.txt", "dir")