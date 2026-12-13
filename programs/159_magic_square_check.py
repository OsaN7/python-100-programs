def is_magic(square):
    n = len(square)
    target = sum(square[0])
    rows = all(sum(row) == target for row in square)
    cols = all(sum(col) == target for col in zip(*square))
    diag1 = sum(square[i][i] for i in range(n)) == target
    diag2 = sum(square[i][n - 1 - i] for i in range(n)) == target
    return rows and cols and diag1 and diag2

print(is_magic([[2, 7, 6], [9, 5, 1], [4, 3, 8]]))
print(is_magic([[1, 2], [3, 4]]))
