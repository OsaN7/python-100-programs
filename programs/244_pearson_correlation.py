from statistics import mean

def pearson(xs, ys):
    mx, my = mean(xs), mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5
    return num / den

print(round(pearson([1, 2, 3, 4, 5], [2, 4, 5, 4, 5]), 3))
