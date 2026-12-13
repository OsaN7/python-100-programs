from collections import Counter

a = Counter("mississippi")
b = Counter("missouri")
print("Top two:", a.most_common(2))
print("Sum:", a + b)
print("Difference:", a - b)
print("In both:", a & b)
print("Total letters:", sum(a.values()))
