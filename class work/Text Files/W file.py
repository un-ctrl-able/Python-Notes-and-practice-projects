# modes => read, write, append
# variableName = open(fileName, mode)
# variableName.write(stringValue)
# variableName.close()

fileHandle = open("myFile.txt", "w")
fileHandle.write("This is my first line\n")
fileHandle.write("This is my second line\n")
fileHandle.close()

# TASK 55: Create a text file that stores names of the students until user enters 0