a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]
result = [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]
for row in result:
    print(row)
