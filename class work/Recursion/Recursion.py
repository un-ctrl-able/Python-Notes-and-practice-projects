# Recursion is a method/function that is defined in term of itself, this method will call itself
# FACTORIAL n! = n * (n-1)!
# BASE CASE (stopping condition): n = 1 -> 1
# GENERAL CASE anything besides the base case
def factorial(n):
    # BASE CASE
    if n == 1:
        return 1
    else:
        return n * factorial(n-1)
print (factorial(4))

















#TASK 59: write a recursive program to countDown(n)
#example => n = 5
#output 5, 4, 3, 2, 1


#TASK 60: write a recursive program to countύρ (π)
#example => n = 5
#output 1, 2, 3, 4, 5


#TASK 61: write a recursive function to find nth term of fibonacci sequence
#example => 6
#return => 8
#nth term = (n-2)th term + (n-1)th term