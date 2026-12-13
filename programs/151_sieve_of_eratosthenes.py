def sieve(n):
    if n < 2:
        return []
    flags = [True] * (n + 1)
    flags[0] = flags[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if flags[i]:
            for j in range(i * i, n + 1, i):
                flags[j] = False
    return [i for i, is_prime in enumerate(flags) if is_prime]

limit = int(input("Primes up to: "))
primes = sieve(limit)
print(f"{len(primes)} primes found")
print(primes[:50])
