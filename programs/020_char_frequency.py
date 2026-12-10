from collections import Counter

text = input("Enter text: ").replace(" ", "")
for char, count in sorted(Counter(text).items()):
    print(f"{char}: {'#' * count} ({count})")
