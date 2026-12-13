def percentile(data, p):
    data = sorted(data)
    k = (len(data) - 1) * p / 100
    f = int(k)
    c = min(f + 1, len(data) - 1)
    return data[f] + (data[c] - data[f]) * (k - f)

scores = [55, 60, 65, 70, 75, 80, 85, 90, 95]
for p in (25, 50, 90):
    print(f"P{p}: {percentile(scores, p)}")
