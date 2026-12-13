def flood_fill(grid, r, c, new):
    old = grid[r][c]
    if old == new:
        return grid
    stack = [(r, c)]
    while stack:
        y, x = stack.pop()
        if 0 <= y < len(grid) and 0 <= x < len(grid[0]) and grid[y][x] == old:
            grid[y][x] = new
            stack += [(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)]
    return grid

picture = [
    [1, 1, 0, 0],
    [1, 0, 0, 2],
    [1, 1, 0, 2],
]
for row in flood_fill(picture, 0, 0, 7):
    print(row)
