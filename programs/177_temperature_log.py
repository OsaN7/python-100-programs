import statistics

readings = {"Mon": 18.5, "Tue": 21.0, "Wed": 19.2, "Thu": 24.8, "Fri": 22.1}

print(f"Average: {statistics.mean(readings.values()):.1f}")
print(f"Median:  {statistics.median(readings.values()):.1f}")
print("Hottest day:", max(readings, key=readings.get))
print("Coldest day:", min(readings, key=readings.get))
for day, temp in readings.items():
    print(f"{day} {'#' * int(temp)} {temp}")
