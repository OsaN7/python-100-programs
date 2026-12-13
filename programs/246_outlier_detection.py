from statistics import quantiles

data = [10, 12, 12, 13, 12, 11, 14, 13, 15, 102, 12, 14]
q1, _, q3 = quantiles(data, n=4)
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print("Bounds:", round(low, 2), round(high, 2))
print("Outliers:", [x for x in data if x < low or x > high])
