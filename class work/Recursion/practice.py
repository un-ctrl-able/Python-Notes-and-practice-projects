# create a recursive functon that returns sum of all values from 1 to n

# 1+2+3+4+5

#base case => n=1
#recursive case => n-1
def sumAll(n):
    sum = 0
    if n == 1:
        sum = n
    else:
        sum = n + sumAll(n - 1)
    return sum


print(sumAll(5))

