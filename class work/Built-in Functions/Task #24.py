# take an input from user and output if its a palindrome

thisStr= input("enter a string ")
if thisStr == thisStr[::-1]:
    print ("its a palindrome")