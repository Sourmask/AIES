board = [" " for _ in range(9)]

def print_board():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
    print()

def check_winner(b, player):
    win = [(0,1,2),(3,4,5),(6,7,8),
           (0,3,6),(1,4,7),(2,5,8),
           (0,4,8),(2,4,6)]
    return any(b[x]==b[y]==b[z]==player for x,y,z in win)

def is_full(b):
    return " " not in b

# -------- Minimax --------
def minimax(b, is_max):
    if check_winner(b, "O"): return 1   # computer
    if check_winner(b, "X"): return -1  # user
    if is_full(b): return 0

    if is_max:
        best = -100
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                best = max(best, minimax(b, False))
                b[i] = " "
        return best
    else:
        best = 100
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                best = min(best, minimax(b, True))
                b[i] = " "
        return best

def best_move():
    best_val = -100
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            val = minimax(board, False)
            board[i] = " "
            if val > best_val:
                best_val = val
                move = i
    return move

# -------- Game Loop --------
print("Positions: 0 to 8")
print_board()

while True:
    user = int(input("Enter position (0-8): "))
    if board[user] != " ":
        print("Invalid move!")
        continue

    board[user] = "X"
    print_board()

    if check_winner(board, "X"):
        print("You win!")
        break
    if is_full(board):
        print("Draw!")
        break

    comp = best_move()
    board[comp] = "O"
    print("Computer chose:", comp)
    print_board()

    if check_winner(board, "O"):
        print("Computer wins!")
        break
    if is_full(board):
        print("Draw!")
        break

    