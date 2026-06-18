# take an input and output if the input is prime


num = int(input("enter a value "))
count = 0
for i in range(2, num):
    if num%i == 0:
        count = count + 1
if count>0:
    print ("number is not prime")
else:
    print("the number is prime")


