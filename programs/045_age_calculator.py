from datetime import date

born = date.fromisoformat(input("Birth date (YYYY-MM-DD): "))
today = date.today()
years = today.year - born.year - ((today.month, today.day) < (born.month, born.day))
print(f"You are {years} years old ({(today - born).days} days).")
