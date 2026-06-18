# # print a staircase of size assigned by the input
# # eg 3 = #
#          ##
#          ###
#
#

n = int(input("enter a value "))

for i in range(1, n + 1):
        spaces = " " * (n - i)
        hashes = "#" * i
        print(hashes + spaces )


# num = int(input("enter a value "))
# char = "#"
# for i in range(1,num+1):
#     for j in range (i,num+1):
#         print(char, end="")