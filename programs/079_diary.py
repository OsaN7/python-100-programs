from datetime import date
from pathlib import Path

folder = Path.home() / ".python100_diary"
folder.mkdir(exist_ok=True)
entry_file = folder / f"{date.today()}.txt"

text = input("Today's entry (leave empty to read today's): ")
if text:
    with entry_file.open("a") as f:
        f.write(text + "\n")
    print("Saved.")
elif entry_file.exists():
    print(entry_file.read_text())
else:
    print("No entry yet today.")
