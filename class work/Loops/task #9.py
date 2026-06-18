# input a number and output every digit as a word
# limit 3 digits only
#ex input 123
# output one two three

thisnum = int(input("enter a number: "))

digit1 = thisnum//100
digit2 = (thisnum - digit1*100)//10
digit3 = (thisnum - digit1*100) - digit2*10

count =0
for i in ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"):
    if count == digit1:
        print(i, end=" ")
    else:
        count += 1

count =0
for i in ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"):
    if count == digit2:
        print(i, end=" ")
    else:
        count += 1

count =0
for i in ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"):
    if count == digit3:
        print(i, end=" ")
    else:
        count += 1