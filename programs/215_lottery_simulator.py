import random

random.seed(3)
ticket = set(random.sample(range(1, 50), 6))
print("Your numbers:", sorted(ticket))

draws = 200_000
matches = [len(ticket & set(random.sample(range(1, 50), 6))) for _ in range(draws)]
for n in range(7):
    print(f"{n} matches: {matches.count(n) / draws:.4%}")
