SLABS = [(20, 4), (30, 6.5), (50, 8), (float("inf"), 9.5)]

def bill(units):
    total, remaining = 0, units
    for size, rate in SLABS:
        used = min(remaining, size)
        total += used * rate
        remaining -= used
        if remaining <= 0:
            break
    return total

for units in (15, 40, 120):
    print(f"{units:4} units -> {bill(units):.2f}")
