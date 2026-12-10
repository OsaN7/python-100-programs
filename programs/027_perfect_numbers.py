limit = int(input("Find perfect numbers up to: "))
for n in range(2, limit + 1):
    if sum(d for d in range(1, n) if n % d == 0) == n:
        print(n)
