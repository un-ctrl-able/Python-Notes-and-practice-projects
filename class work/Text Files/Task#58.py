#task 58   ask user for name as input , copy all the manes from file used in task 57
# and copy it in the new file named newFile.txt except the input name

newhandle= open("newFile.txt" ,"w")
oldHandle = open("newFile.txt", "r")

userinput = input("enter the name not too copy")

line = oldHandle.readline()
while len(line) > 0:
    if line.strip() != userinput:
        newhandle.write(line)
    line = oldHandle.readline()
newhandle.close()
oldHandle.close()
