def bubble_sort(items):
    items = items[:]
    for i in range(len(items)):
        for j in range(len(items) - i - 1):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
    return items

print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))
