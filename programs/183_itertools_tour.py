from itertools import combinations, permutations, product

items = ["a", "b", "c"]
print("Pairs:", list(combinations(items, 2)))
print("Ordered pairs:", list(permutations(items, 2)))
print("3-bit numbers:", ["".join(map(str, bits)) for bits in product([0, 1], repeat=3)])
