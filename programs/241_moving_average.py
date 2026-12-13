def moving_average(values, window):
    if window < 1:
        raise ValueError("window must be at least 1")
    out, total = [], 0
    for i, v in enumerate(values):
        total += v
        if i >= window:
            total -= values[i - window]
        if i >= window - 1:
            out.append(round(total / window, 2))
    return out

print(moving_average([1, 2, 3, 4, 5, 6], 3))
