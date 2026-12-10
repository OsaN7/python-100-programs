def knapsack(items, capacity):
    dp = [0] * (capacity + 1)
    for weight, value in items:
        for c in range(capacity, weight - 1, -1):
            dp[c] = max(dp[c], dp[c - weight] + value)
    return dp[capacity]

# (weight, value) pairs
print(knapsack([(1, 1), (3, 4), (4, 5), (5, 7)], 7))
