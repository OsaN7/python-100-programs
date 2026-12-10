from datetime import datetime

target = datetime.fromisoformat(input("Target date (YYYY-MM-DD): "))
delta = target - datetime.now()
if delta.total_seconds() < 0:
    print("That date has already passed.")
else:
    hours = delta.seconds // 3600
    print(f"{delta.days} days and {hours} hours to go")
