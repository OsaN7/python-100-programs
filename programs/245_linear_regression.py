def fit(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    slope = (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
             / sum((x - mx) ** 2 for x in xs))
    return slope, my - slope * mx

slope, intercept = fit([1, 2, 3, 4, 5], [2, 4, 5, 4, 5])
print(f"y = {slope:.2f}x + {intercept:.2f}")
print("Prediction for x = 6:", round(slope * 6 + intercept, 2))
