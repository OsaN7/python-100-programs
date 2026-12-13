from collections import Counter
from itertools import product

counts = Counter(a + b for a, b in product(range(1, 7), repeat=2))
for total in sorted(counts):
    chance = counts[total] / 36
    print(f"{total:2} {'#' * counts[total]:<6} {chance:.1%}")
