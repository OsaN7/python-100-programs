import random

SIZE = 8
snake = [(4, 4)]
food = (random.randrange(SIZE), random.randrange(SIZE))
moves = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}

while True:
    for r in range(SIZE):
        print("".join(
            "O" if (r, c) == snake[0] else "o" if (r, c) in snake
            else "*" if (r, c) == food else "." for c in range(SIZE)))
    key = input("Move (w/a/s/d, q to quit): ").lower()
    if key == "q":
        break
    if key not in moves:
        continue
    dr, dc = moves[key]
    head = (snake[0][0] + dr, snake[0][1] + dc)
    if not (0 <= head[0] < SIZE and 0 <= head[1] < SIZE) or head in snake:
        print(f"Game over! Score: {len(snake) - 1}")
        break
    snake.insert(0, head)
    if head == food:
        food = (random.randrange(SIZE), random.randrange(SIZE))
    else:
        snake.pop()
