from datetime import datetime
from pathlib import Path

FILE = Path.home() / ".python100_notes.txt"
note = input("Write a note (leave empty to read all notes): ")
if note:
    with FILE.open("a") as f:
        f.write(f"[{datetime.now():%Y-%m-%d %H:%M}] {note}\n")
    print("Saved.")
elif FILE.exists():
    print(FILE.read_text())
