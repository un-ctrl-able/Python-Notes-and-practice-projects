#TASK 30: throw a dice 100 times and output average of all the dice thrown

import random
avg = 0
for i in range(1,101):
    thisnum = random.randint(1,6)
    avg = avg + thisnum
print ("the average is ", int(avg/100))

