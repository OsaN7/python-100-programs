import random

random.seed(1)
TRIALS = 10_000

def shared_birthday(people):
    days = [random.randrange(365) for _ in range(people)]
    return len(set(days)) < people

for group in (10, 23, 40, 60):
    hits = sum(shared_birthday(group) for _ in range(TRIALS))
    print(f"{group:2} people: {hits / TRIALS:.1%} chance of a shared birthday")
