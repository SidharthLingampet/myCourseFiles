f = open("file1.txt", "r")
# r/rt->text mode - > reading mod w/wt->text mode -> writing mode rb -> binarymode wb -> binarymode
content = f.read()
print(content)
f.close()

f1 = open("write.txt", "w") # if the file already exists the file entire content will be cleared and written as new
# multiline text
string = '''
mike is a good guy and lives in japan
he is a software engineer
'''
f1.write(string)
f1.close()
# append is almost as as write but it does not clear file if the file is not empty
f2 = open("file1.txt", "a")
string1 = '''
hey he is also clever
'''
f2.write(string1)
f2.close()