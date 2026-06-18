# take 2 inputs frm user and shuffele them into one


# import random
# thisStr1= input("enter a string ")
# thisStr2= input("enter a string ")
# newstr = ""
# for i in range (len(thisStr1)):
#     newstr = newstr + thisStr1[randint()]


# 1. Get the two strings
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# 2. Create an empty string to hold the result
shuffled = ""

# 3. Figure out which word is longer so we don't miss any letters
if len(str1) > len(str2):
    max_length = len(str1)
else:
    max_length = len(str2)

# 4. Loop through every position from 0 to the end of the longest word
for i in range(max_length):

    # If the current index 'i' exists in str1, add that letter
    if i < len(str1):
        shuffled = shuffled + str1[i]

    # If the current index 'i' exists in str2, add that letter
    if i < len(str2):
        shuffled = shuffled + str2[i]

# 5. Output the result
print("Shuffled result:", shuffled)