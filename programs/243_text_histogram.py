from collections import Counter

data = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5]
for value, count in sorted(Counter(data).items()):
    print(f"{value} | {'#' * count} {count}")
