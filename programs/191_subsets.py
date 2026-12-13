def subsets(items):
    result = [[]]
    for item in items:
        result += [s + [item] for s in result]
    return result

for s in subsets([1, 2, 3]):
    print(s)
