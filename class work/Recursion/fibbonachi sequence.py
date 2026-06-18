#  create a func that returns the nth term in fibbonacci sequence
#   1 1 2 3 5 8 13 21 34 55 ...
#   1 2 3 4 5 6  7  8  9 10
# base case => n=1 and n = 2
# nth => (n-1) + (n-2)

def fibbonacci(n):
    if n==1 or n == 2 :
        return 1
    else:
        return fibbonacci(n-1) +fibbonacci(n-2)

print(fibbonacci(37))