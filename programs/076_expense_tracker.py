import csv
from collections import defaultdict
from pathlib import Path

FILE = Path.home() / ".python100_expenses.csv"

amount = input("Amount (leave empty to see summary): ")
if amount:
    category = input("Category: ")
    with FILE.open("a", newline="") as f:
        csv.writer(f).writerow([category, amount])
    print("Saved.")
elif FILE.exists():
    totals = defaultdict(float)
    for category, amt in csv.reader(FILE.open()):
        totals[category] += float(amt)
    for category, total in totals.items():
        print(f"{category}: {total:.2f}")
