# TASK 47: Make a function that takes an integer array and a target integer
# value as parameter return indices of the two numbers such
# that they add up to target
# Example: (1,3,7,11) target: 8
# Return (0,2)

list = []
list.append(1)
list.append(5)
list.append(4)
list.append(12)
list.append(11)
list.append(2)

def sumfinder (sum):
    for i in range(1,6):
        for j in range(1, 6):
            if list[i] + list[j] == sum:
               return print (i,j)
    return ("sum not found")

result= sumfinder(9)
print(result)