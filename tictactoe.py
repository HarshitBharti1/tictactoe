'''we will make the dictionary using board
    in which keys will be located(i.e : top-left, mid-right,etc.)
    and initally its values will be empty space and then after ever move
    we will change value according to players move
'''

theBoard = {'7': ' ' , '8': ' ' , '9': ' ' , 
            '4': ' ' , '5': ' ' , '6': ' ' ,
            '1': ' ' , '2': ' ' , '3': ' ' }

board_keys = []

for key in theBoard:
    board_keys.append(key)

'''we will have to print the updated board after every move in the game
    thus we will make a function in which well define the printboard function
    so that we can easily print the board by just calling the function'''

def printBoard(board):
    print(board['7'] + '|' + board['8'] + '|' + board['9'])
    print('-+-+-')
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print('-+-+-')
    print(board['1'] + '|' + board['2'] + '|' + board['3'])

def game():

    turn = 'X'
    count = 0

    for i in range(10):
        printBoard(theBoard)
        print("Its your turn," + turn + ". Move to which place?")

        move = input()

        if theBoard[move] == ' ':
            theBoard[move] =  turn
            count += 1
        else:
            print("That place is already filled.\nMove to which place?")
            continue

        if count >= 5:
            if theBoard['7'] == theBoard['8'] == theBoard['9'] != ' ': #ACROSS THE TOPPP!!!
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** "+turn + " won. **** ")
                break
            elif theBoard['4'] ==  theBoard['5'] == theBoard['6'] != ' ': #ACROSS THE MIDDLE!!!
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** "+turn + " won. **** ")
                break
            elif theBoard['1'] == theBoard['2'] == theBoard['3'] != ' ': #ACROSS THE BOTTOM!!!
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** "+turn + " won. **** ")
                break
            elif theBoard['1'] == theBoard['4'] == theBoard['7'] != ' ': #down the left side
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** "+turn + " won. **** ")
                break
            elif theBoard['2'] == theBoard['5'] == theBoard['8'] != ' ': #down the middle
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** "+turn + " won. **** ")
                break
            elif theBoard['3'] == theBoard['6'] == theBoard['9'] != ' ': #down the right side
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** "+turn + " won. **** ")
                break
            elif theBoard['7'] == theBoard['5'] == theBoard['3'] != ' ': #diagonal
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** "+turn + " won. **** ")
                break
            elif theBoard['1'] == theBoard['5'] == theBoard['9'] != ' ': #diagonal
                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** "+turn + " won. **** ")
                break
            
        #if neither X or O has won and the board is full
        if count == 9:
            print("\nGame Over.\n")
            print("ITS A TIE!!!")

        #now changee player moves
        if turn == 'X':
            turn = 'O'
        else:
            turn = 'X'

        #ask player to restart the game or not
    restart = input("Do you want to play again?(y/n)")
    if restart == 'y' or restart == 'Y':
        for key in board_keys:
            theBoard[key] = " "

        game()

if __name__ == "__main__":
    game()