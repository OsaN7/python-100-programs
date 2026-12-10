def rotate(items, k):
    k %= len(items)
    return items[-k:] + items[:-k]

print(rotate([1, 2, 3, 4, 5], 2))
