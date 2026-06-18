# task57 edit the file from task 55 and add 3 more names

filehandle = open("newFile.txt", "a")
userInput = input("Enter a student name: ")
for count in range(1, 3):
    filehandle.write(userInput + "\n")
    userInput = input("Enter a student name: ")
filehandle.close()


