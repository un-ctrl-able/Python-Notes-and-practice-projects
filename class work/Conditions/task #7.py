# ask user for 3 inputs and output them in asc order
a = int(input("enter a number: "))
b = int(input("enter a number: "))
c = int(input("enter a number: "))

if a <= b and a <= c:
        # 'a' is the smallest number
        if b <= c:
            print(a, b, c) # a <= b <= c
        else:
            print(a, c, b) # a <= c <= b
elif b <= a and b <= c:
        # 'b' is the smallest number
        if a <= c:
            print(b, a, c) # b <= a <= c
        else:
            print(b, c, a) # b <= c <= a
else:
        # 'c' must be the smallest number
        if a <= b:
            print(c, a, b) # c <= a <= b
        else:
            print(c, b, a) # c <= b <= a


