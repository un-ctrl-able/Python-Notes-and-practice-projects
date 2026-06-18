# TASK 44: Keep taking students names as input from the user
# until user enters 0. Output total names that were input

names = []
name = str(input("enter a name "))
count= 0
while name != str("0"):
    names.append(name)
    count += 1
    name = input("enter a name ")
print(names)
print(count)