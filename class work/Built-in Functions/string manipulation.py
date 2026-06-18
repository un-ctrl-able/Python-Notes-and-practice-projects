myString = "Cedar College"
print(len(myString)) # len(String) => returns the number of characters
print(myString.upper()) # string.upper() => converts to upper case
print(myString.lower()) # string.lower() => converts to lower case
print(myString[0]) # string[position]
print(myString[3])
print(myString[0:3]) # string[start:end] => stops before the end position
print(myString[3:10])
print(myString[10])
print(myString[-2]) # length - value => 13 - 2 = 11
print(myString[2:-2])
print(myString[-10:18])
print(myString[:5]) # default start = 0
print(myString[3:]) # default end = Length
print(myString[::3]) # [start:end:iteration]
print(myString[::-1])
for i in myString: # picks 1 character from the string in each iteration
    print(i)
myString = "  Cedar  "
print(myString.strip()) # string.strip() => removes leading and trailing spaces
myString = myString.strip() + "Hello" + myString.strip() # => concat
print(myString)

print (ord("A"))
print(chr(97))