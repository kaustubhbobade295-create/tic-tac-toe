import random

def print_board(board):
    #Prints the current state of the 3x3 tic tac toe grid.
    print(f"\n {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} \n")

def check_winner(board):
    #Checking rows, columns, and diagonals for a winner.Three consecutive X or O in a row or column or diagonally means a win.
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Horizontal
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Vertical
        [0, 4, 8], [2, 4, 6]             # Diagonal
    ]
    
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] != " ":
            return board[condition[0]]
    
    if " " not in board:
        return "Tie"
    
    return None

def main():
    # Initializing board with empty spaces
    board = [" "] * 9
    print("Welcome to Tic-Tac-Toe!")
    print("Positions are 0-8, starting from top-left to bottom-right.")
    print_board(board)

    while True:
        # --- Human Turn (X) ---
        try:
            move = int(input("Enter your move (0-8): "))
            if board[move] != " ":
                print("That spot is taken! Try again.")
                continue
        except (ValueError, IndexError):
            print("Invalid input. Please enter a number between 0 and 8.")
            continue

        board[move] = "X"
        
        # Checking if Human won
        result = check_winner(board)
        if result:
            break

        # --- Computer's Turn (O) ---
        print("Computer is thinking...")
        free_spaces = [i for i, space in enumerate(board) if space == " "]
        if free_spaces:
            computer_move = random.choice(free_spaces)
            board[computer_move] = "O"
        
        print_board(board)

        # Check if Computer won
        result = check_winner(board)
        if result:
            break

    # Final result display
    print_board(board)
    if result == "Tie":
        print("It's a draw!")
    else:
        print(f"The winner is {result}!")

if __name__ == "__main__":
    main()

