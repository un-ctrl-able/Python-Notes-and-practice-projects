# TASK 55: Create a text file that stores names of the students until user enters 0
fileHandle = open("newFile.txt", "w")
userInput = input("Enter a student name: ")
while userInput != "0":
    fileHandle.write(userInput + "\n")
    userInput = input("Enter a student name: ")
fileHandle.close()