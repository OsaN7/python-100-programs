def insertion_sort(items):
    items = items[:]
    for i in range(1, len(items)):
        key, j = items[i], i - 1
        while j >= 0 and items[j] > key:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = key
    return items

print(insertion_sort([12, 11, 13, 5, 6]))
