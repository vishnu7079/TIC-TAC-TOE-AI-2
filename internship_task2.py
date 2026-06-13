import math
import os

# Constants for the players
HUMAN = "X"
AI = "O"
EMPTY = " "


def print_board(board):
    """Renders the game board in the console."""
    os.system("cls" if os.name == "nt" else "clear")
    print("\n    0   1   2 ")
    print("  " + "-" * 13)
    for i, row in enumerate(board):
        print(f"{i} | {row[0]} | {row[1]} | {row[2]} |")
        print("  " + "-" * 13)
    print()


def check_winner(board):
    """Checks if there is a winner. Returns 'X', 'O', 'Tie', or None."""
    # Check rows and columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] != EMPTY:
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] != EMPTY:
            return board[0][i]

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != EMPTY:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != EMPTY:
        return board[0][2]

    # Check for empty spaces (if none, it's a tie)
    for row in board:
        if EMPTY in row:
            return None

    return "Tie"


def minimax(board, depth, is_maximizing, alpha, beta):
    """Minimax algorithm enhanced with Alpha-Beta Pruning."""
    score = check_winner(board)

    # Base cases: return static evaluation scores
    if score == AI:
        return 10 - depth
    if score == HUMAN:
        return depth - 10
    if score == "Better luck next time":
        return 0

    if is_maximizing:
        best_score = -math.inf
        for r in range(3):
            for c in range(3):
                if board[r][c] == EMPTY:
                    board[r][c] = AI
                    eval_score = minimax(board, depth + 1, False, alpha, beta)
                    board[r][c] = EMPTY 
                    best_score = max(best_score, eval_score)
                    alpha = max(alpha, eval_score)
                    if beta <= alpha:
                        break 
        return best_score
    else:
        best_score = math.inf
        for r in range(3):
            for c in range(3):
                if board[r][c] == EMPTY:
                    board[r][c] = HUMAN
                    eval_score = minimax(board, depth + 1, True, alpha, beta)
                    board[r][c] = EMPTY 
                    best_score = min(best_score, eval_score)
                    beta = min(beta, eval_score)
                    if beta <= alpha:
                        break
        return best_score


def find_best_move(board):
    """Finds the optimal move for the AI using Minimax."""
    best_score = -math.inf
    move = (-1, -1)

    for r in range(3):
        for c in range(3):
            if board[r][c] == EMPTY:
                board[r][c] = AI
                score = minimax(board, 0, False, -math.inf, math.inf)
                board[r][c] = EMPTY
                if score > best_score:
                    best_score = score
                    move = (r, c)
    return move


def play_game():
    """Main game loop."""
    board = [[EMPTY for _ in range(3)] for _ in range(3)]
    print_board(board)

    print("Welcome to Tic-Tac-Toe AI!")
    print("You are 'X' and the AI is 'O'.")
    choice = input("Do you want to play first? (yes/no): ").strip().lower()

    current_turn = HUMAN if choice == "yes" else AI

    while True:
        winner = check_winner(board)
        if winner:
            print_board(board)
            if winner == "Tie":
                print("It's a tie! Well played.")
            else:
                print(f"Player {winner} wins the game!")
            break

        if current_turn == HUMAN:
            print_board(board)
            print("--- Your Turn ---")
            try:
                row = int(input("Enter row (0, 1, or 2): "))
                col = int(input("Enter column (0, 1, or 2): "))

                if board[row][col] == EMPTY:
                    board[row][col] = HUMAN
                    current_turn = AI
                else:
                    print("\n[!] That cell is already occupied! Try again.")
                    input("Press Enter to continue...")
            except (ValueError, IndexError):
                print("\n[!] Invalid input. Please enter numbers between 0 and 2.")
                input("Press Enter to continue...")
        else:
            # AI's Turn
            print("AI is calculating the best move...")
            row, col = find_best_move(board)
            if row != -1 and col != -1:
                board[row][col] = AI
            current_turn = HUMAN


if __name__ == "__main__":
    play_game()