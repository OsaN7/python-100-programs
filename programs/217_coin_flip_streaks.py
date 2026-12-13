import random

random.seed(5)
flips = [random.choice("HT") for _ in range(1000)]
longest = current = 1
for prev, cur in zip(flips, flips[1:]):
    current = current + 1 if cur == prev else 1
    longest = max(longest, current)
print("Heads:", flips.count("H"), "Tails:", flips.count("T"))
print("Longest streak:", longest)
