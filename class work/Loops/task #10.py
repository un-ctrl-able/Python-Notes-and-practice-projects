# use loops to print a multiplication table of input


num = int(input("enter a value "))
for i in range(1, 11):
    print (num, "x", i, "=", num*i)