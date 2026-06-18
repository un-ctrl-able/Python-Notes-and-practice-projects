#ask user for 5 inputs and output the largest and smallest number.


# 1. Get Inputs (replace with actual input calls)
num1 = int(input("enter a number: "))# get input 1
num2 = int(input("enter a number: "))# get input 2
num3 = int(input("enter a number: "))# get input 3
num4 = int(input("enter a number: "))# get input 4
num5 = int(input("enter a number: "))# get input 5

# 2. Initialize
max_num = num1
min_num = num1

# 3. Compare with num2
if num2 > max_num:
    max_num = num2
if num2 < min_num:
    min_num = num2

# 4. Compare with num3
if num3 > max_num:
    max_num = num3
if num3 < min_num:
    min_num = num3

# 5. Compare with num4
if num4 > max_num:
    max_num = num4
if num4 < min_num:
    min_num = num4

# 6. Compare with num5
if num5 > max_num:
    max_num = num5
if num5 < min_num:
    min_num = num5

# 7. Output Results
print("The largest number is:", max_num)
print("The smallest number is:", min_num)
