def ways(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b

for n in (1, 2, 5, 10, 30):
    print(f"{n} steps: {ways(n)} ways")
