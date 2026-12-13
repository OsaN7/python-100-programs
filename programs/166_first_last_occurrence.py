from bisect import bisect_left, bisect_right

def first_last(items, x):
    low = bisect_left(items, x)
    if low == len(items) or items[low] != x:
        return -1, -1
    return low, bisect_right(items, x) - 1

data = [1, 2, 2, 2, 3, 4, 4, 5]
for target in (2, 4, 9):
    print(target, first_last(data, target))
