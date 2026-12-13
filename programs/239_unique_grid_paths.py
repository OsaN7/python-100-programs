def unique_paths(rows, cols):
    row = [1] * cols
    for _ in range(rows - 1):
        for c in range(1, cols):
            row[c] += row[c - 1]
    return row[-1]

print(unique_paths(3, 7), unique_paths(3, 2))
