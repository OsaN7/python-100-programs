import json
from pathlib import Path

FILE = Path.home() / ".python100_contacts.json"
contacts = json.loads(FILE.read_text()) if FILE.exists() else {}

while True:
    cmd = input("add / search / list / quit: ").strip().lower()
    if cmd == "add":
        name = input("Name: ")
        contacts[name] = {"phone": input("Phone: "), "email": input("Email: ")}
        FILE.write_text(json.dumps(contacts, indent=2))
    elif cmd == "search":
        term = input("Search: ").lower()
        for name, info in contacts.items():
            if term in name.lower():
                print(name, info)
    elif cmd == "list":
        for name, info in contacts.items():
            print(name, info)
    elif cmd == "quit":
        break
