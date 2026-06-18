# take input from user and tell whether no. of parenthisis are correct

thisStr= input("enter a string ")
opencount = 0
closecount = 0
ordercheck = 0
for i in range(len(thisStr)):

    if thisStr[i] == chr(40):
        opencount = opencount+1
        if ordercheck > 0 or ordercheck < 0:
            print("order of par wrong")
        ordercheck = ordercheck+1


    elif thisStr[i] == chr(41):
        closecount = closecount+1
        ordercheck = ordercheck - 1



if opencount == closecount:
    print("correct input")
else:
    print("there is a mistake")