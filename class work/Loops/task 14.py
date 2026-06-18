# ask user fur total students in class and take input of all student marks
# and output the average highest and lowest marks

students = int(input("enter total number of students "))
lowest = 99999999999999999999999999999999999999999999999999999999999999
highest =0
avg = 0
for i in range(1,students + 1):

    marks = int(input(print("enter marks of student ", i)))
    avg = avg + marks
    if marks < lowest:
        lowest = marks
    elif marks > highest:
        highest = marks
avg= avg/students
print ("highest marks are ", highest)
print ("lowest marks are ", lowest)
print ("average marks are ", avg)

