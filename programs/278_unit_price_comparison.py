products = [("Small", 250, 1.20), ("Medium", 500, 2.10), ("Large", 1000, 3.90)]

for name, grams, price in products:
    print(f"{name:7} {price / grams * 100:.2f} per 100g")

best = min(products, key=lambda p: p[2] / p[1])
print("Best value:", best[0])
