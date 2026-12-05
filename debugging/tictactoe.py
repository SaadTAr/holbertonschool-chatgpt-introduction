#!/usr/bin/python3


def print_board(board):
    """Print the 3x3 board."""
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def check_winner(board):
    """Return True if a player has three in a row."""
    for row in board:
        if row.count(row[0]) == len(row) and row[0] != " ":
            return True

    for col in range(len(board[0])):
        if (board[0][col] == board[1][col] == board[2][col]
                and board[0][col] != " "):
            return True

    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return True

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return True

    return False


def is_full(board):
    """Return True if there is no empty spot left."""
    return all(cell != " " for row in board for cell in row)


def get_position(prompt):
    """Ask for 0, 1 or 2 until the input is valid."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter 0, 1 or 2.")
            continue
        if value not in (0, 1, 2):
            print("Out of range. Please enter 0, 1 or 2.")
            continue
        return value


def tic_tac_toe():
    board = [[" "] * 3 for _ in range(3)]
    player = "X"
    while True:
        print_board(board)
        row = get_position("Enter row (0, 1, or 2) for player " + player + ": ")
        col = get_position("Enter column (0, 1, or 2) for player " + player + ": ")
        if board[row][col] != " ":
            print("That spot is already taken! Try again.")
            continue
        board[row][col] = player
        if check_winner(board):
            print_board(board)
            print("Player " + player + " wins!")
            return
        if is_full(board):
            print_board(board)
            print("It's a draw!")
            return
        player = "O" if player == "X" else "X"


if __name__ == "__main__":
    tic_tac_toe()
