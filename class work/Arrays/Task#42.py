# TASK 43: Use the array from task 42 and find average marks

studentmarks =[]
studentmarks= [int(input("marks of student ")) for i in range(10)]
total = 0

for marks in studentmarks:
    total += marks

print(total/10)