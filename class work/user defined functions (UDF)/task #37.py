# Take a parameter and output true if all char are uppercase, else output False
from operator import truth

def allcaps(thisStr):
    flag = True
    for i in range(0,len(thisStr)):
        if ord(thisStr[i]) > 90:
             flag= False
    return flag
print(allcaps(" HELLOVg WORLD#$$7329 "))