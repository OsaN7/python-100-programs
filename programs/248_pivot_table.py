from collections import defaultdict

sales = [("north", "bag", 120), ("south", "bag", 80), ("north", "wallet", 45),
         ("south", "wallet", 60), ("north", "bag", 30)]

table = defaultdict(lambda: defaultdict(int))
for region, product, amount in sales:
    table[region][product] += amount

products = sorted({product for _, product, _ in sales})
print(f"{'':8}" + "".join(f"{p:>8}" for p in products))
for region in sorted(table):
    print(f"{region:8}" + "".join(f"{table[region][p]:>8}" for p in products))
