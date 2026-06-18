# TASK 51: Make two player tic tac toe
import random
from itertools import count


def displayboard(myarr):
    for row in range (len((myarr))):
        for col in range (len(myarr[row])):
            print (myarr[row][col], end=" ")
        print()

tictac = [ ["_ " for i in range(3)] for j in range(3)]

def player1 ():
    row = int(input ("row? "))
    col = int(input ("col? "))
    tictac [row]  [col]= "X "



def player2 () :
    row = int(input("row? "))
    col = int(input("col? "))
    tictac[row][col] = "O "
while count != 9 and 
turn = random.randint (1,2)
turn = turn % 2
if turn == 1 :
    player1()
else:
    player2()

displayboard(tictac)
