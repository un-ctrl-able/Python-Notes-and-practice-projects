board = [    [0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0]     ]

def displayboard(myarr):
    for row in range (len((myarr))):
        for col in range (len(myarr[row])):
            print (myarr[row][col], end=" ")
        print()


print (len(board)) #total no of rows

print (len(board[0]))

board[0][0]= 1  #array name [row][col] = value
board[2][4]= "x"
print(board)



displayboard(board)



# arrayname = [ [initial value for column in range(total cols)] for rows in range(total rows]
Easyarray = [ ["X " for column in range(6)] for rows in range(6)]
displayboard(Easyarray)





# TASK 50: Make a 2D plane of 3X3 for the robot from TASK 38. But when the robot
# hits the edge it moves to the other side
# TASK 52: For an image for 5 x 5 pixels where each pixel stores color code between
# 0 - 255. Create a function that takes array and the percentage increase of colour
# increase the colour of all pixels
# TASK 53: Convert TASK 47 to one player tic tac toe
# TASK 54: Ask user for total salesperson in a shop. Store sales of each
# salesperson for each month of the year. Output the average sales of each salesperson
# and for the store for the entire year