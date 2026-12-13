from statistics import mean, pstdev

def min_max(values):
    lo, hi = min(values), max(values)
    if hi == lo:
        return [0.0] * len(values)
    return [round((v - lo) / (hi - lo), 3) for v in values]

def z_scores(values):
    m, s = mean(values), pstdev(values)
    return [round((v - m) / s, 3) for v in values]

data = [10, 20, 30, 40, 50]
print(min_max(data))
print(z_scores(data))
