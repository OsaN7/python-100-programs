for n in range(100, 1000):
    if sum(int(d) ** 3 for d in str(n)) == n:
        print(n)
