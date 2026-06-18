
# ARRAY => DATA STRUCTURE, STORES SAME DATA TYPE IN A LIST, SINGLE IDENTIFIER, SIZE IN PREDEFINED
x = ["apple", "banana", "cherry"] # ==> list
print(type(x))

x = ("apple", "banana", "cherry")    # ==>tuple
print(type(x))


x = {"name" : "John", "age" : 36}  #==> dict
print(type(x))

    # LIST => DATA STRUCTURE, CAN STORE DIFF DATA TYPES, SINGLE IDENTIFIER, SIZE CAN CHANGE
    # LIST AS AN ARRAY => IT SHOULD STORE ONLY 1 DATA TYPE
list = []  # show that this is an empty list
list.append("zain")
list.append("ahmed")
list.append("fatima")
print(list)
print(list[1])
print(len(list[0]))
print (list[0][0]) #list [index]{position within the str}



for i in range(len(list)) :
    print(list[i])

    list[1] = "Waseem"
    for name in list:
        print(name)
        print("bhdbh")

    list2 = [1, 2, 3, 4, 5]
    for i in list2:
            print(i)

# list = [ initialValue for i in range(totalIndices) ]
list3 = [i for i in range(10)]
print("list 3 ", list3)


list4= [input("enterr a value: ") for i in range (3)]
print(list4)




# TASK 41: Ask user for 10 inputs of student marks and store it in an array
# TASK 42: Use the array from task 41 and find average marks
# TASK 43: Keep taking students names as input from the user
# until user enters 0. Output total names that were input
# TASK 44: Use the array from task 43 and find the shortest name
# TASK 45: Make three arrays for 10 students, one for math marks,
# one for CS marks, one for Physics marks. Take input of all the marks
# TASK 46: Use the arrays from TASK 45 and output highest and lowest marks
# of each subject, average scores for each student, average marks for each subject
# & average marks for the class
# TASK 47: Make a function that takes an integer array and a target integer
# value as parameter return indices of the two numbers such
# that they add up to target
# Example: (1,3,7,11) target: 8
# Return (0,2)
# TASK 48: Make a bubble sort function that takes an array as a parameter
# and returns sorted array
# TASK 49: Make a function that takes an array as a parameter
# and sorts the array using the function from TASK 48
# and removes any duplicates in the array return the final array
