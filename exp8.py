def print_board(board):
    for i in range(3):
        print(board[3 * i], board[3 * i + 1], board[3 * i + 2])
    print()


def is_winner(board, player):
    # Winning combinations
    win_combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    for combo in win_combos:
        if all(board[i] == player for i in combo):
            return True
    return False


def is_board_full(board):
    return all(spot != '_' for spot in board)


def evaluate(board):
    if is_winner(board, 'X'):
        return 10
    elif is_winner(board, 'O'):
        return -10
    else:
        return 0


def get_possible_moves(board):
    return [i for i, spot in enumerate(board) if spot == '_']


def minimax(board, depth, is_maximizing):
    score = evaluate(board)

    # Base cases
    if score == 10 or score == -10:
        return score
    if is_board_full(board):
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for move in get_possible_moves(board):
            board[move] = 'X'
            score = minimax(board, depth + 1, False)
            board[move] = '_'
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for move in get_possible_moves(board):
            board[move] = 'O'
            score = minimax(board, depth + 1, True)
            board[move] = '_'
            best_score = min(score, best_score)
        return best_score


def best_move(board):
    best_score = -float('inf')
    move = None
    for possible_move in get_possible_moves(board):
        board[possible_move] = 'X'
        score = minimax(board, 0, False)
        board[possible_move] = '_'
        if score > best_score:
            best_score = score
            move = possible_move
    return move


def play_game():
    board = ['_' for _ in range(9)]
    print("Tic-Tac-Toe Game")
    print("You are 'O', AI is 'X'")
    print_board(board)

    while True:
        # Human turn
        try:
            human_move = int(input("Enter your move (0-8): "))
        except ValueError:
            print("Please enter a valid number between 0 and 8.")
            continue

        if human_move < 0 or human_move > 8:
            print("Invalid range! Try again.")
            continue

        if board[human_move] != '_':
            print("Invalid move! Try again.")
            continue

        board[human_move] = 'O'
        print_board(board)

        if is_winner(board, 'O'):
            print("🎉 You win!")
            break
        if is_board_full(board):
            print("It's a draw!")
            break

        # AI turn
        ai_move = best_move(board)
        board[ai_move] = 'X'
        print("AI moves at", ai_move)
        print_board(board)

        if is_winner(board, 'X'):
            print("🤖 AI wins!")
            break
        if is_board_full(board):
            print("It's a draw!")
            break


if __name__ == "__main__":
    play_game()
