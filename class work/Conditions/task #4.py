# Take your siblings age and users age as input  and output who is older

userAge = int(input("enter a your age: "))
sibAge = int(input("enter a your siblings age: "))
if sibAge > userAge:
    print("your sibling is older")
elif sibAge < userAge:
    print("you are older")
else:
    print("you both are twins")
    