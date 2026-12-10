from datetime import date

a = date.fromisoformat(input("First date (YYYY-MM-DD): "))
b = date.fromisoformat(input("Second date (YYYY-MM-DD): "))
days = abs((b - a).days)
print(f"{days} days ({days // 7} weeks and {days % 7} days)")
