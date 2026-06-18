def countUp(n):
    # BASE CASE
    if n == 1:
        print(n)
    else:
        countUp(n-1)
        print(n)
print (countUp(4))