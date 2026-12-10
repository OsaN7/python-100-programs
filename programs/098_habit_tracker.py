import json
from datetime import date
from pathlib import Path

FILE = Path.home() / ".python100_habits.json"
data = json.loads(FILE.read_text()) if FILE.exists() else {}

habit = input("Habit to check off today (leave empty to see all): ")
if habit:
    data.setdefault(habit, [])
    if str(date.today()) not in data[habit]:
        data[habit].append(str(date.today()))
    FILE.write_text(json.dumps(data, indent=2))
for name, days in data.items():
    print(f"{name}: {len(days)} day(s) done")
