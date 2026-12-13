import csv
import io
from collections import defaultdict

data = """region,product,sales
north,bag,120
south,bag,80
north,wallet,45
south,wallet,60
north,bag,30
"""

totals = defaultdict(int)
for row in csv.DictReader(io.StringIO(data)):
    totals[row["region"]] += int(row["sales"])

for region, total in sorted(totals.items(), key=lambda item: -item[1]):
    print(f"{region:8}{total:6}")
