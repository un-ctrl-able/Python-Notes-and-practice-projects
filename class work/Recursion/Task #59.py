
#TASK 59: write a recursive program to countDown(n)
#example => n = 5
#output 5, 4, 3, 2, 1


def countdown(n):
    # BASE CASE
    if n == 1:
        print(n)
    else:
        print(n)
        countdown(n-1)
print (countdown(4))