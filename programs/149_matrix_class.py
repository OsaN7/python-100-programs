class Matrix:
    def __init__(self, rows):
        self.rows = rows

    def __add__(self, other):
        return Matrix([[a + b for a, b in zip(r1, r2)]
                       for r1, r2 in zip(self.rows, other.rows)])

    def __mul__(self, other):
        cols = list(zip(*other.rows))
        return Matrix([[sum(a * b for a, b in zip(row, col)) for col in cols]
                       for row in self.rows])

    def transpose(self):
        return Matrix([list(row) for row in zip(*self.rows)])

    def __repr__(self):
        return "\n".join(" ".join(f"{x:4}" for x in row) for row in self.rows)

a = Matrix([[1, 2], [3, 4]])
b = Matrix([[5, 6], [7, 8]])
print(a + b)
print()
print(a * b)
print()
print(a.transpose())
