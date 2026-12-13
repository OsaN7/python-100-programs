import math

def parking_fee(minutes):
    if minutes <= 15:
        return 0
    hours = math.ceil(minutes / 60)
    return min(hours * 30, 200)

for minutes in (10, 45, 125, 600):
    print(f"{minutes:4} min -> {parking_fee(minutes)}")
