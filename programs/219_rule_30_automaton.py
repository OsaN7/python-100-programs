width, rule = 31, 30
row = [0] * width
row[width // 2] = 1

for _ in range(15):
    print("".join("#" if cell else "." for cell in row))
    row = [
        (rule >> (row[(i - 1) % width] * 4 + row[i] * 2 + row[(i + 1) % width])) & 1
        for i in range(width)
    ]
