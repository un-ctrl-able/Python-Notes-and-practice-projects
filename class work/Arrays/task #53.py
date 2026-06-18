# TASK 53: Convert TASK 47 to one player tic tac toe

def changeToken (token):
  if token == "o":
    return "x"
  else:
    return "o"
def validateInputs (ttt, row, col):
  while ttt[row] [col] != "-":
    print("Already in use")
    row = int(input("Re-enter row: "))
    col = int(input("Re-enter col: "))
  return row, col
def userInput(ttt, token):
  row = int(input("Enter row: "))
  col = int(input("Enter col: "))
  row, col = validateInputs(ttt, row, col)
  ttt[row][col] = token
  return ttt
def checkWin(ttt):
    for i in range(3):
        if ttt[i][0] == ttt[i][1] == ttt[i][2] != "-":
            return True
        if ttt[0][i] == ttt[1][i] == ttt[2][i] != "-":
            return True
        if ttt[0][0] == ttt[1][1] == ttt[2][2] != "-":
            return True
        if ttt[0][2] == ttt[1][1] == ttt[2][0] != "-":
            return True
    return False

def displayBoard(myArr):
    for row in range(len(myArr)):
        for col in range(len(myArr[row])):
            print(myArr[row][col], end = " ")
        print()

ttt = [["-" for col in range(3)] for row in range(3)]
win = False
turn = 0
token = "o"
displayBoard(ttt)
while not win and turn < 9:
    token = changeToken(token)
    print("Turn for", token)
    turn += 1
    ttt = userInput(ttt, token)
    win = checkWin(ttt)
    displayBoard(ttt)

if win:
    print("Congrats", token)
else:
    print("Draw")