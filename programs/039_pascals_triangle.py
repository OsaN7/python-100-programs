rows = int(input("Rows: "))
row = [1]
for _ in range(rows):
    print(" ".join(map(str, row)).center(rows * 4))
    row = [a + b for a, b in zip([0] + row, row + [0])]
