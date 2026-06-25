import math

board = [' ' for _ in range(9)]


def print_board():
    """Renders the current game board to the terminal."""
    print("\n")
    for i in range(3):
        row = f" {board[i*3]} | {board[i*3+1]} | {board[i*3+2]} "
        print(row)
        if i < 2:
            print("---+---+---")
    print("\n")


def check_winner(b, player):
   
    win_conditions = [
   
    (0, 1, 2),  
    (3, 4, 5), 
    (6, 7, 8),  
    
   
    (0, 3, 6), 
    (1, 4, 7),  
    (2, 5, 8),  
    
    (0, 4, 8),  
    (2, 4, 6)  
]

    return any(all(b[cell] == player for cell in combo) for combo in win_conditions)


def is_board_full(b):
    """Returns True if no empty spaces remain, signifying a tie."""
    return ' ' not in b


def minimax(b, depth, is_maximizing):
    """The Minimax algorithm that evaluates all possible future moves."""

    if check_winner(b, 'O'): 
        return 10 - depth
    if check_winner(b, 'X'): 
        return depth - 10
    if is_board_full(b):  
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'  
                score = minimax(b, depth + 1, False)
                b[i] = ' '  
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X' 
                score = minimax(b, depth + 1, True)
                b[i] = ' '  
                best_score = min(score, best_score)
        return best_score


def get_best_move():
    """Calculates the optimal move for the AI using Minimax."""
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(board, 0, False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    return move


def play_game():
    """Main game loop handling turns and user input."""
    print("Welcome to Unbeatable Tic-Tac-Toe!")
    print("Positions are numbered 1-9 from top-left to bottom-right:")
    print(" 1 | 2 | 3 \n---+---+---\n 4 | 5 | 6 \n---+---+---\n 7 | 8 | 9 ")
    print("You are 'X' (goes first). The AI is 'O'.")

    while True:
        print_board()

       
        while True:
            try:
                move = int(input("Enter your move (1-9): ")) - 1
                if 0 <= move <= 8 and board[move] == ' ':
                    board[move] = 'X'
                    break
                print("Invalid move. Space is occupied or out of bounds.")
            except ValueError:
                print("Please enter a valid number between 1 and 9.")

      
        if check_winner(board, 'X'):
            print_board()
            print("Impossible! You beat the AI!") 
            break
        if is_board_full(board):
            print_board()
            print("It's a draw! Perfect play from both sides.")
            break

       
        print("AI is calculating...")
        ai_move = get_best_move()
        board[ai_move] = 'O'

        if check_winner(board, 'O'):
            print_board()
            print("AI wins! Better luck next time.")
            break
        if is_board_full(board):
            print_board()
            print("It's a draw!")
            break


if __name__ == "__main__":
    play_game()
