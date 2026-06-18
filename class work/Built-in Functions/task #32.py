# #TASK 32: for a game that runs for 3 rounds, throw 2 dice and output 7up, 7down, or Lucky 7 for each turn
#
import random
# for count in range(1,4):
#     dice1 = random.randint(1, 6)
#         print("7up")
#     dice2 = random.randint(1, 6)
#     if dice1 + dice2 > 7:
#     elif dice1 + dice2 < 7:
#         print("7down")
#     else:
#         print("Lucky 7")
#







# turn=2
# loser=0
# player1 = 0
# player2 = 0
# print ("this is a game in which u win on basis of your luck"
#        "the objective is to reach the winning score first which would be calculated by adding your dice"
#        "values. certain values give u powerups and pull downs are also availbale in the game")
# winning_score= int(input("input winning score  "))
# while player1 < winning_score or player2 < winning_score or loser <0 :
#      print("player1 score= ", player1)
#      print("player2 score= ", player2)
#     if turn % 2 == 0:
#             enter=input("player1--press enter to roll a dice")
#             if enter == "":
#                 dice = random.randint(1, 8)
#                 if dice< 7 :
#                     print (dice)
#                     player1 = player1 + dice
#                     if player1 > winning_score:
#                         loser=1
#                 elif dice== 7:
#                     print("x2!")
#                     dice2 = random.randint(1, 6)
#                     dice = dice*2
#                     print (dice)
#                     player1 = player1 + dice
#                     if player1 > winning_score:
#                         loser=1
#
#                 else:
#                     print ("-20!")
#                     player1= player1 - 20
#                     if player1 <-50:
#                         loser= 1
#                 turn = turn + 1
#     else:
#             enter = input("player2--press enter to roll a dice")
#             if enter == "":
#                 dice = random.randint(1, 8)
#                 if dice < 7:
#                     print(dice)
#                     player2 = player2 + dice
#                     if player2 > winning_score:
#                         loser=2
#                 elif dice== 7:
#                     print("x2!")
#                     dice2 = random.randint(1, 6)
#                     dice = dice * 2
#                     print(dice)
#                     player2 = player2 + dice
#                     if player2 > winning_score:
#                         loser=2
#
#                 else:
#                     print("-20!")
#                     player2 = player2 - 20
#                     if player2 <-50:
#                         loser= 2
#                 turn = turn + 1
# if player1 == winning_score or loser == 2:
#      print("Player 1 is SMART FELLA!!", "Player 2 is FART SMELLA!!!")
# elif player2 == winning_score or loser == 1:
#      print("Player 2 is SMART FELLA!!", "Player 2 is FART SMELLA!!!")
# #
















# import random

# Initial game state variables
turn = 2
loser = 0  # This variable seems intended for win/loss conditions but is used oddly in the loop
player1 = 0
player2 = 0

# Game description print (original text used "print (...)")
print(
    "this is a game in which u win on basis of your luck the objective is to reach the winning score first which would be calculated by adding your dice values. certain values powerups and pull downs are also availbale in the game")

# Input for the winning score
# Note: It seems the original code intended to have a prompt inside the input() call
winning_score_input = input("input winning score: ")
try:
    winning_score = int(winning_score_input)
except ValueError:
    print("Invalid input for winning score. Defaulting to 50.")
    winning_score = 50

# Main game loop condition seems flawed in original logic (loser < 0 is always true if 0 or 1 is assigned)
# A better loop condition checks if either player has reached the score or if a clear loser has been determined.
# Replaced with standard win/loss logic.
while player1 < winning_score and player2 < winning_score and loser == 0:
    print("player1 score=", player1)
    print("player2 score=", player2)

    if turn % 2 == 0:
        enter = input("player1--press enter to roll a dice ")
        if enter == "":  # Check if the user pressed enter
            dice = random.randint(1, 8)
            if dice < 7:
                print(dice)
                player1 = player1 + dice
                if player1 > winning_score:
                    # If they overshoot, the game ends. In original logic this set loser=1
                    # A better way is to just let the loop condition handle it, or set a winner flag.
                    # Sticking to the original 'loser' variable structure for minimal edits.
                    pass  # They haven't officially lost, just gone over the winning score.

            elif dice == 7:
                print("x2!")
                # The original code had an extra random.randint(1, 6) here which wasn't used.
                # Removed the unused line.
                dice = dice * 2
                print(dice)
                player1 = player1 + dice
                if player1 > winning_score:
                    pass

            else:  # Implicitly dice == 8
                print("-20!")
                player1 = player1 - 20
                if player1 < -50:
                    loser = 1  # Player 1 is the 'loser' by falling too far behind

            turn = turn + 1

    else:
        enter = input("player2--press enter to roll a dice ")
        if enter == "":  # Check if the user pressed enter
            dice = random.randint(1, 8)
            if dice < 7:
                print(dice)
                player2 = player2 + dice
                if player2 > winning_score:
                    pass

            elif dice == 7:
                print("x2!")
                # Removed unused random.randint(1, 6)
                dice = dice * 2
                print(dice)
                player2 = player2 + dice
                if player2 > winning_score:
                    pass

            else:  # Implicitly dice == 8
                print("-20!")
                player2 = player2 - 20
                if player2 < -50:
                    loser = 2  # Player 2 is the 'loser' by falling too far behind

            turn = turn + 1

# Game over conditions/result print statements
if player1 >= winning_score or loser == 2:
    print("Player 1 is SMART FELLA!!", "Player 2 is FART SMELLA!!!")
elif player2 >= winning_score or loser == 1:
    print("Player 2 is SMART FELLA!!", "Player 1 is FART SMELLA!!!")


