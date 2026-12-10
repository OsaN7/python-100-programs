factors = {
    ("km", "miles"): 0.621371,
    ("miles", "km"): 1.609344,
    ("kg", "lb"): 2.204623,
    ("lb", "kg"): 0.453592,
    ("m", "ft"): 3.28084,
    ("ft", "m"): 0.3048,
}

value = float(input("Value: "))
src = input("From unit: ").lower()
dst = input("To unit: ").lower()
if (src, dst) in factors:
    print(f"{value} {src} = {value * factors[(src, dst)]:.3f} {dst}")
else:
    print("Unsupported conversion. Try:", sorted(factors))
