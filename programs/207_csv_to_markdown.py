import csv
import io

data = "name,qty,price\nbag,2,19.99\nwallet,5,9.50\n"
header, *body = csv.reader(io.StringIO(data))

print("| " + " | ".join(header) + " |")
print("|" + "|".join(" --- " for _ in header) + "|")
for row in body:
    print("| " + " | ".join(row) + " |")
