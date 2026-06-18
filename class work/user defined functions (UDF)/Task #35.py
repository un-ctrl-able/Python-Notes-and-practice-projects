
# MAke a function that takes 3 parameters and it calls
# another function that takes 2 parameters at a time and returns sum of both parameters
# call the other function for each unique comobination of 3 parameters
# return total of all sums returned
#example Parameter: 1 2 3
# return 12

def sumTwo(a,b):
    return a+b

def sumThree(a, b, c):
    return sumTwo(a, b) + sumTwo(a, c) + sumTwo(b, c)
print(sumThree(1, 2, 3))