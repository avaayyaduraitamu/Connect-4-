# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Name:         Avanthika Ayyadurai
# Section:      473
# Assignment:   Connect Four
# Date:         11 30 2022

# Instructions on how to play the game 
print()
print("Welcome, you guys are here to play Connect 4!")
print("Here is the instructions on how to play Connect 4")
print("1.Players choose a color disk between yellow or red ")
print("2.Once players have decided which on color disk, the player that chooses the yellow disk will go first")
print("3.When it is your turn, enter a colunm number between 1 and 7 in the termina-l down below")
print("4.Your goal is to get 4 in a row either horizontally, vertically, or diagona-lly")
print("5.If you want to end the game early, press the letter 'e' or 'E' ")
print()

# Dimensions of the Board Game 
rows = 6
columns = 7

# Game board class object that is used to store the current state of the game and handle user input until one of the players has won the game
class boardGame():
    # Contains instance variables that are used in the functions  
    def __init__(access):
        access.board = [[' ' for _ in range(columns)] for _ in range(rows)]
        access.turns = 0
        access.last_turn = [-1, -1] # [row, colunm]

    #Shows the board game before the players begin to play
    def displayBoardGame(access):
        print("\n")
        # Number the columns. That way it is easier to seperate the colunms
        for colunm in range(columns):
            print(f"    {colunm+1}    ", end="")
        print("\n")

        # Print the slots of the game board
        for row in range(rows):
            print(' ', end="|")
            for colunm in range(columns):
                print(f"    {access.board[row][colunm]}   ", end="|")
            print("\n")

        print(f"{'-' * 67}\n")

    # Used to distingush player 1 and player 2's turn
    def whose_turn(access):
        user_players = ['🟡', '🔴']
        return user_players[access.turns % 2]
    
    # Checks to see the rows and columns are shaped like a board game is shaped 
    def confined_in_Boardgame(access, row, colunm):
        return (row >= 0 and row < rows and colunm >= 0 and colunm < columns)

    def turn(access, column):
        # Search bottom up for an empty slot
        for i in range(5, -1, -1):
            if access.board[i][column] == ' ':
                access.board[i][column] = access.whose_turn()
                access.last_turn = [i, column]

                access.turns += 1
                return True

        return False
    # Check to see if a player has won the game 
    def confirmWinner(access):
        last_row = access.last_turn[0]
        last_column = access.last_turn[1]
        last_spot = access.board[last_row][last_column]

        # [row, column] direction, matching spot count, locked boolean value for that spot
        directions = [[[-1, 0], 0, True], 
                      [[1, 0], 0, True], 
                      [[0, -1], 0, True],
                      [[0, 1], 0, True],
                      [[-1, -1], 0, True],
                      [[1, 1], 0, True],
                      [[-1, 1], 0, True],
                      [[1, -1], 0, True]]
        
        # Search outwards looking for matching color disks 
        for s in range(4):
            for direction in directions:
                r = last_row + (direction[0][0] * (s+1))
                c = last_column + (direction[0][1] * (s+1))

                if direction[2] and access.confined_in_Boardgame(r, c) and access.board[r][c] == last_spot:
                    direction[1] += 1
                else:
                    # Stop searching in this direction
                    direction[2] = False

        # Check possible direction pairs for 4 disks in a row
        for i in range(0, columns, 2):
            if (directions[i][1] + directions[i+1][1] >= 3):
                access.displayBoardGame()
                print(f"Congrats, {last_spot} is the winner! Thank you for playing the game!")
                return last_spot  

        # There are no winners as of now 
        return False
    
# When the game begins 
def playTheGame():
    # Initialize the game board
    game = boardGame()

    end_game = False
    while not end_game:
        game.displayBoardGame()

        # Ask the user for input, but only accept valid turns or ends the game early
        valid_move = False
        while not valid_move:
            user_move = input(f"{game.whose_turn()}'s Turn - pick a column (1-{columns}) or press 'e' to exit: ")
            try:
                # Exits the game with the letter e whether it is capital or lowercase
                if user_move.lower() == "e":
                    print()
                    print("You have exited the game")
                    print()
                    return end_game
                if user_move == "0":
                    print("Bad input! Again, choose a number between 1 and 7. Please and thank you!")
                    user_move = input(f"{game.whose_turn()}'s Turn - pick a column (1-{columns}) or press 'e' to exit: ")
                valid_move = game.turn(int(user_move)-1)
            except:
                print(f"Bad input! Again, choose a number between 1 and {columns}. Please and thank you!")

        # End the game if there is a winner
        end_game = game.confirmWinner()
        
        # If there are no disks to place on the game board and neither players have the same four color disks in a row, then the game is a tie
        if not any(' ' in x for x in game.board):
            print("The game is a draw.")
            return

# Being executed in main file of the program
if __name__ == '__main__':
    playTheGame()












# References were made in packt website (Python basic game objects) and in geeksforgeeks website (Pythons Classes and Objects)  