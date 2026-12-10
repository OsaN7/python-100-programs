board = [" "] * 9
wins = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

def show():
    for i in (0, 3, 6):
        print("|".join(board[i:i + 3]))
        if i < 6:
            print("-+-+-")

player = "X"
for _ in range(9):
    show()
    move = int(input(f"{player}, choose a square (1-9): ")) - 1
    if board[move] != " ":
        print("Taken, you lose your turn!")
    else:
        board[move] = player
    if any(all(board[i] == player for i in line) for line in wins):
        show()
        print(f"{player} wins!")
        break
    player = "O" if player == "X" else "X"
else:
    print("Draw")
