# TASK 50: Make a 2D plane of 3X3 for the robot from TASK 38. But when the robot
# hits the edge it moves to the other side




# For a 3x3 2d plane, where the robot starts from 0,0 (Top Left), keep
# taking inputs from the use such as WSAD
# move the robot to that pos without going out of bound
# display the robot in the plane after each move
# use functions for each movement

#    # . .
#    . . .
#    . . .



robot_x = 0
robot_y = 0
GRID_SIZE = 3


def showGame(x, y):
    for i in range(GRID_SIZE):
        row = ""
        for j in range(GRID_SIZE):
            if i == y and j == x:
                row += " # "
            else:
                row += " . "
        print(row)
    print()


def move_up(x, y):
    if y > 0:
        y -= 1
    else:
        y = 2
    return x, y


def move_down(x, y):
    if y < GRID_SIZE - 1:
        y += 1
    else:
        y = 0
    return x, y


def move_left(x, y):
    if x > 0:
        x -= 1
    else:
        x = 2
    return x, y


def move_right(x, y):
    if x < GRID_SIZE - 1:
        x += 1
    else:
        x = 0
    return x, y


print("Let # be robot (free ma itna hi milta ha ^_^)")
print("Use W (up), S (down), A (left), D (right). Type Q to quit.\n")
showGame(robot_x, robot_y)

while True:
    move = input("Enter move: ").upper()
    if move == "Q":
        print("maza aya??")
        break
    elif move == "W":
        robot_x, robot_y = move_up(robot_x, robot_y)
    elif move == "S":
        robot_x, robot_y = move_down(robot_x, robot_y)
    elif move == "A":
        robot_x, robot_y = move_left(robot_x, robot_y)
    elif move == "D":
        robot_x, robot_y = move_right(robot_x, robot_y)
    else:
        print("Invalid input! Use W, S, A, D, or Q.")
        continue

    showGame(robot_x, robot_y)