"""
CodSoft AI Internship - Task 2
Tic-Tac-Toe AI using the Minimax algorithm
Run: python main.py
"""

HUMAN = "X"
AI = "O"
EMPTY = " "


def print_board(board):
    print()
    for row in range(3):
        print(" " + " | ".join(board[row * 3:(row + 1) * 3]))
        if row < 2:
            print("---+---+---")
    print()


def winner(board):
    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    for a, b, c in lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def minimax(board, is_maximizing, depth=0):
    """Score a position. Faster wins and slower losses score better."""
    result = winner(board)
    if result == AI:
        return 10 - depth
    if result == HUMAN:
        return depth - 10
    if EMPTY not in board:
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                score = minimax(board, False, depth + 1)
                board[i] = EMPTY
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                score = minimax(board, True, depth + 1)
                board[i] = EMPTY
                best_score = min(best_score, score)
        return best_score


def best_ai_move(board):
    best_score = -float("inf")
    move = None
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, False)
            board[i] = EMPTY
            if score > best_score:
                best_score = score
                move = i
    return move


def main():
    board = [EMPTY] * 9
    print("TIC-TAC-TOE: You are X, the AI is O.")
    print("Choose a position from 1 to 9:")
    print(" 1 | 2 | 3\n---+---+---\n 4 | 5 | 6\n---+---+---\n 7 | 8 | 9")

    while True:
        print_board(board)
        try:
            move = int(input("Your move (1-9): ")) - 1
        except ValueError:
            print("Please enter a number from 1 to 9.")
            continue

        if move < 0 or move > 8 or board[move] != EMPTY:
            print("That position is unavailable. Try again.")
            continue

        board[move] = HUMAN
        if winner(board) == HUMAN:
            print_board(board)
            print("Congratulations! You win.")
            break
        if EMPTY not in board:
            print_board(board)
            print("It's a draw.")
            break

        ai_move = best_ai_move(board)
        board[ai_move] = AI
        print(f"AI chooses position {ai_move + 1}.")

        if winner(board) == AI:
            print_board(board)
            print("AI wins. Better luck next time!")
            break
        if EMPTY not in board:
            print_board(board)
            print("It's a draw.")
            break


if __name__ == "__main__":
    main()
