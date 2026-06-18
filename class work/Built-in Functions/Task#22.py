# take an input and outpot strings of increasing size
# eg "computer" => c co com comp...

thisStr= input("enter a string ")
for i in range(len(thisStr)+1):
    print(thisStr[:i], end=(" "))
    