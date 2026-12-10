import json
from pathlib import Path

FILE = Path.home() / ".python100_todo.json"
todos = json.loads(FILE.read_text()) if FILE.exists() else []

while True:
    cmd = input("add / done / list / quit: ").strip().lower()
    if cmd == "add":
        todos.append({"task": input("Task: "), "done": False})
    elif cmd == "done":
        i = int(input("Task number: ")) - 1
        todos[i]["done"] = True
    elif cmd == "list":
        for i, t in enumerate(todos, 1):
            print(f"{i}. [{'x' if t['done'] else ' '}] {t['task']}")
    elif cmd == "quit":
        break
    FILE.write_text(json.dumps(todos, indent=2))
