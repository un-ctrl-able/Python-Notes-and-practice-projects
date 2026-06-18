# TASK 45: Use the array from task 43 and find the shortest name



names = []
name = str(input("enter a name "))
count= 0
while name != str("0"):
    names.append(name)
    count += 1
    name = input("enter a name ")
print(names)


shortest = len(names[0])

for i in range(1,len(names)):
    if len(names[i]) < len(names[shortest]):
        shortest = i

print (names[shortest])