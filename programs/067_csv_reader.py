import csv
import io

data = "name,age,city\nAsha,25,Pokhara\nBikash,30,Kathmandu\n"
for row in csv.DictReader(io.StringIO(data)):
    print(f"{row['name']} ({row['age']}) from {row['city']}")
