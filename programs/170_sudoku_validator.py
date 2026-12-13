def is_valid_sudoku(grid):
    digits = set(range(1, 10))
    rows = all(set(row) == digits for row in grid)
    cols = all(set(col) == digits for col in zip(*grid))
    boxes = all(
        {grid[r + i][c + j] for i in range(3) for j in range(3)} == digits
        for r in range(0, 9, 3) for c in range(0, 9, 3)
    )
    return rows and cols and boxes

solved = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]
print(is_valid_sudoku(solved))
solved[0][0] = 3
print(is_valid_sudoku(solved))
