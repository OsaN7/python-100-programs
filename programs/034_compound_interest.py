principal = float(input("Principal: "))
rate = float(input("Annual rate (%): ")) / 100
years = int(input("Years: "))
amount = principal * (1 + rate) ** years
print(f"After {years} years: {amount:.2f}")
