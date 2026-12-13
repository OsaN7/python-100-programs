from collections import deque

maze = [
    "S..#....",
    ".#.#.##.",
    ".#...#..",
    ".####.#.",
    "......#E",
]

def solve(maze):
    rows, cols = len(maze), len(maze[0])
    start = next((r, c) for r in range(rows) for c in range(cols) if maze[r][c] == "S")
    queue = deque([(start, [start])])
    seen = {start}
    while queue:
        (r, c), path = queue.popleft()
        if maze[r][c] == "E":
            return path
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and maze[nr][nc] != "#" and (nr, nc) not in seen):
                seen.add((nr, nc))
                queue.append(((nr, nc), path + [(nr, nc)]))
    return None

path = solve(maze)
print(len(path) - 1, "steps")
grid = [list(row) for row in maze]
for r, c in path[1:-1]:
    grid[r][c] = "*"
print("\n".join("".join(row) for row in grid))
