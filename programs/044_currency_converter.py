# Example fixed rates relative to 1 USD. Update them for real use.
rates = {"USD": 1.0, "EUR": 0.92, "GBP": 0.79, "INR": 83.0, "NPR": 133.0}

amount = float(input("Amount: "))
src = input(f"From {list(rates)}: ").upper()
dst = input(f"To {list(rates)}: ").upper()
print(f"{amount} {src} = {amount / rates[src] * rates[dst]:.2f} {dst}")
