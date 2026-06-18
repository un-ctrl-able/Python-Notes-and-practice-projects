#READ MODE => r
#cursor is at the top line left corner

filehandle = open ("myfile.txt", "r")
# # read line () reads one line from the file and moves the cursor to the next line
# line = filehandle.readline().strip()
# #strip() removes leading and trailing whitespaces
# print(line)
# line = filehandle.readline().strip()
# print(line)
# filehandle.close()


#to read file till the end of file

line = filehandle.readline()# we dont use .strip() here bcz it would count
                            # the paragraph spacing as 0 charactersan hence
                            # count it as EOF
while len(line) > 0:
    print(line.strip())
    line = filehandle.readline()
filehandle.close()

#task #56 read the file from task 55 and and output the tota nunm of lines
