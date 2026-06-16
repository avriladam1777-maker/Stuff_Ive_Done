#  A simple Tic-Tac-Toe game
# Players 'X' and 'O' take turn inputing their position on the command line using numbers 1-9
# 1 | 2 | 3
# ---------
# 4 | 5 | 6
# ---------
# 7 | 8 | 9
#


# The Game Board 
board = {
    1: ' ', 2: ' ', 3: ' ',
    4: ' ', 5: ' ', 6: ' ',
    7: ' ', 8: ' ', 9: ' '
}

# TODO: update the gameboard with the user input
def markBoard(position, mark):
    board[position] = mark
    return


# TODO: print the game board as described at the top of this code skeleton
# Will not be tested in Part 1
def printBoard():
    newValues = []
    for k, v in board.items():
        if v == ' ':
            newValues += str(k)
        else:
            newValues += v
    a = newValues
    print("\n",a[0],"|",a[1],"|",a[2],"\
        \n ---------\n",a[3],"|",a[4],"|",a[5],"\
        \n ---------\n",a[6],"|",a[7],"|",a[8],"\n")

    return


# TODO: check for wrong input, this function should return True or False.
# True denoting that the user input is correct
# you will need to check for wrong input (user is entering invalid position) or position is out of bound
# another case is that the position is already occupied
def validateMove(position):
    if position != '':
        try:
            position = int(position)
            if 0 < position < 10:
                if board[position] == ' ':
                    return True
                else:
                    print("Position is occupied. Please Try Again.\n")
                    return False
            else:
                print("Position is out of bounds. Please Try Again.\n")
                return False
        except ValueError:
            print("Position must be a number. Please Try Again.\n")
    else:
        print("Position is invalid. Please Try Again.\n")
        return False



# TODO: list out all the combinations of winning, you will neeed this
# one of the winning combinations is already done for you
winCombinations = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [1, 5, 9],
    [3, 5, 7],
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9]
]

# TODO: implement a logic to check if the previous winner just win
# This method should return with True or False
def checkWin(player):
    arr_x = []
    arr_o = []
    for k, v in board.items():
        if v == 'X':
            arr_x.append(k)
        elif v == 'O':
            arr_o.append(k)
    
    if player == 'X':
        for i in winCombinations:
            if set(i).issubset(arr_x):
                return True
        return False

    elif player == 'O':
        for i in winCombinations:
            if set(i).issubset(arr_o):
                return True
        return False


# TODO: implement a function to check if the game board is already full
# For tic-tac-toe, tie bascially means the whole board is already occupied
# This function should return with boolean
def checkFull():
    for v in board.values():    
        if v == ' ':
            return False
    else:
        return True



#########################################################
## Copy all your code/fucntions in Part 1 to above lines
## (Without Test Cases)
#########################################################

gameEnded = False
currentTurnPlayer = 'X'
Again = True

# entry point of the whole program
def start_game():
    print('Game started: \n\n' +
        ' 1 | 2 | 3 \n' +
        ' --------- \n' +
        ' 4 | 5 | 6 \n' +
        ' --------- \n' +
        ' 7 | 8 | 9 \n')

# TODO: Complete the game play logic below
# You could reference the following flow
# 1. Ask for user input and validate the input
# 2. Update the board
# 3. Check win or tie situation
# 4. Switch User
def tic_tac_toe():
    global gameEnded, currentTurnPlayer, Again
    while not gameEnded: 
        move = input(currentTurnPlayer + "'s turn, input: ")
        if validateMove(move) == True:
            markBoard(int(move),currentTurnPlayer)
            printBoard()
            if checkFull() == False:
                if checkWin(currentTurnPlayer) == True:
                    print(currentTurnPlayer + ' Won!')
                    gameEnded = True
                    Again = False
                else:
                    if currentTurnPlayer == "X":
                        currentTurnPlayer = "O"
                    else:
                        currentTurnPlayer = "X"
                    pass
            else:
                print("Game is a tie.")
                gameEnded = True
                Again = False
        else:
            pass

start_game()
tic_tac_toe()
while gameEnded == True and Again == False:
    play_again = input("Do you want to play again?\n[Y/N]: ")
    if play_again != None:
        if play_again != "y" or "n" or "Y" or "N":
            user_input = play_again.upper()
            if user_input == "Y":
                gameEnded = False
                print("Reset Complete")
                board = {
                    1: ' ', 2: ' ', 3: ' ',
                    4: ' ', 5: ' ', 6: ' ',
                    7: ' ', 8: ' ', 9: ' '
                }
                start_game()
                tic_tac_toe()
            else:
                Again = True
        else:
            print("Wrong input. Try again with [Y/N]")
    else:
        print("Try again with [Y/N]")


# Bonus Point: Implement the feature for the user to restart the game after a tie or game over
