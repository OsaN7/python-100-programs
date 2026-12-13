from itertools import accumulate

changes = [1000, -200, -50, 300, -120, -400]
for i, (change, balance) in enumerate(zip(changes, accumulate(changes)), 1):
    print(f"{i}. {change:+6} -> {balance:6}")
