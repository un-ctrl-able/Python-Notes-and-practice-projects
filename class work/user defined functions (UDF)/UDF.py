# PROCEDURES VALUE RETURN VALUE OF FUNCTION
# FUNCTIONS RETURN VALUE OF FUNCTION
#def function(parameter, ...):
  # statement(s)
 # return value/variable
# in python, you can return multiple values which replaces the need for by reference in procedures

# PROBLEM 12: Create a function that takes 2 numbers as parameter and return
# the larger value
def largerValue(a, b):
  if a > b:
    return a, "this is the first parameter"
  else:
    return b, "this is the second parameter"




# how to usethis funnction
ans, stringans = largerValue(5,6)
print (ans)
print(stringans)




# HomeWork

# TASK 36: make a function that takes a string parameter
# and returns a string with reversed vowels
# EXAMPLE: icecream
# return: acecreim
# TASK 37: Take a parameter and return TRUE if all characters are uppercase
# otherwise false
# TASK 38: For a 3X3 2D plane, where a robot starts at 0,0 (Top Left)
# keep taking inputs from the user such as: U, D, L, R
# & move the robot to that position without going out of bound
# display the robot in the plane after each move
# use functions for each movement
# TASK 39: Take two string parameters and return the longest common substring
# EXAMPLE: racecar, carrocer
# RETURN: race
# TASK 40: Take 3 strings as parameters and return camel case concatenated string
# EXAMPLE: computer, science, pakistan
# RETURN: computerSciencePakistan
