def hanoi(n, src, dst, aux, moves):
    if n == 0:
        return
    hanoi(n - 1, src, aux, dst, moves)
    moves.append((src, dst))
    hanoi(n - 1, aux, dst, src, moves)

moves = []
hanoi(3, "A", "C", "B", moves)
print(len(moves), "moves")
for src, dst in moves:
    print(f"{src} -> {dst}")
