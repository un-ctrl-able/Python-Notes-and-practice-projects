#TASK 31: throw a dice and output how many throws does it take to get 1

import random
thisnum = 0
trys =0
while thisnum != 1:
    thisnum = random.randint(1,6)
    trys = trys+1
print(trys)