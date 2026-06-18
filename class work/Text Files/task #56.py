#  task56 read the file from task 55 and and output the tota nunm of lines

fileHandle = open("newfile.txt", "r")

count = 0
line = fileHandle.readline()
while len(line) > 0:
    print(line.strip())
    line = fileHandle.readline()
    count = count + 1
fileHandle.close()
print (count)