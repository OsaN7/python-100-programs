import random

random.seed(42)
position = furthest = 0
for _ in range(1000):
    position += random.choice((-1, 1))
    furthest = max(furthest, abs(position))
print(f"After 1000 steps: at {position}, furthest from start: {furthest}")
