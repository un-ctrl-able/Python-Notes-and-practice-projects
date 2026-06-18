# print a reverse staircas e of size defined through input like task 11

n = int(input("enter a value "))

for i in range( n , 0, -1):
        spaces = " " * (n - i)
        hashes = "#" * i
        print(hashes + spaces )


