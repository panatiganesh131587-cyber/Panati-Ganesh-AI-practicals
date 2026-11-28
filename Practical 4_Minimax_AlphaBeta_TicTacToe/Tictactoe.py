"""Practical 4: Play Tic-Tac-Toe against a minimax computer agent."""

WINNING_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def winner(board):
    for a, b, c in WINNING_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def minimax(board, is_maximizing, use_pruning, alpha, beta, node_count):
    """Score a position: +1 for O, -1 for X, and 0 for a draw."""
    node_count[0] += 1
    result = winner(board)
    if result == "O":
        return 1
    if result == "X":
        return -1
    if " " not in board:
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for index in range(9):
            if board[index] == " ":
                board[index] = "O"
                score = minimax(board, False, use_pruning, alpha, beta, node_count)
                board[index] = " "
                best_score = max(best_score, score)
                if use_pruning:
                    alpha = max(alpha, best_score)
                    if beta <= alpha:
                        break
        return best_score

    best_score = float("inf")
    for index in range(9):
        if board[index] == " ":
            board[index] = "X"
            score = minimax(board, True, use_pruning, alpha, beta, node_count)
            board[index] = " "
            best_score = min(best_score, score)
            if use_pruning:
                beta = min(beta, best_score)
                if beta <= alpha:
                    break
    return best_score


def find_best_move(board, use_pruning=True):
    """Find the best move for O and also return the number of visited nodes."""
    best_score = -float("inf")
    best_position = None
    node_count = [0]

    for index in range(9):
        if board[index] == " ":
            board[index] = "O"
            score = minimax(
                board, False, use_pruning, -float("inf"), float("inf"), node_count
            )
            board[index] = " "
            if score > best_score:
                best_score = score
                best_position = index

    return best_position, best_score, node_count[0]


def print_board(board):
    print()
    for row in range(3):
        cells = []
        for col in range(3):
            index = row * 3 + col
            cells.append(board[index] if board[index] != " " else str(index + 1))
        print(" " + " | ".join(cells))
        if row < 2:
            print("---+---+---")
    print()


def play_game():
    board = [" "] * 9
    print("You are X. The computer is O.")
    print("Enter a position from 1 to 9, or q to quit.")

    while True:
        print_board(board)
        if winner(board) or " " not in board:
            break

        choice = input("Your move: ").strip().lower()
        if choice == "q":
            print("Game closed.")
            return
        if not choice.isdigit() or not 1 <= int(choice) <= 9:
            print("Please enter a number from 1 to 9.")
            continue

        position = int(choice) - 1
        if board[position] != " ":
            print("That position is already used. Try another one.")
            continue

        board[position] = "X"
        if winner(board) or " " not in board:
            break

        computer_move, _, _ = find_best_move(board, use_pruning=True)
        board[computer_move] = "O"
        print("Computer chose position", computer_move + 1)

    print_board(board)
    result = winner(board)
    if result == "X":
        print("You win!")
    elif result == "O":
        print("Computer wins.")
    else:
        print("It is a draw.")


def main():
    print("PRACTICAL 4 - MINIMAX AND ALPHA-BETA PRUNING")
    empty_board = [" "] * 9
    plain_move, plain_score, plain_nodes = find_best_move(empty_board.copy(), False)
    pruned_move, pruned_score, pruned_nodes = find_best_move(empty_board.copy(), True)

    print("Initial-board comparison:")
    print("Minimax       : move", plain_move + 1, "score", plain_score,
          "nodes visited", plain_nodes)
    print("Alpha-beta    : move", pruned_move + 1, "score", pruned_score,
          "nodes visited", pruned_nodes)
    print("Both methods choose an optimal move; alpha-beta skips branches that")
    print("cannot improve the current decision. Now start a game.\n")
    play_game()


if __name__ == "__main__":
    main()
