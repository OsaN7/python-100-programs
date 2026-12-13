"""Usage:
    python3 180_todo_cli.py add "buy milk"
    python3 180_todo_cli.py list
    python3 180_todo_cli.py done 1
"""
import argparse
import json
from pathlib import Path

FILE = Path.home() / ".python100_cli_todo.json"
todos = json.loads(FILE.read_text()) if FILE.exists() else []

parser = argparse.ArgumentParser(description="Tiny todo list")
sub = parser.add_subparsers(dest="command", required=True)
sub.add_parser("list")
add = sub.add_parser("add")
add.add_argument("task")
done = sub.add_parser("done")
done.add_argument("number", type=int)
args = parser.parse_args()

if args.command == "add":
    todos.append({"task": args.task, "done": False})
elif args.command == "done":
    todos[args.number - 1]["done"] = True
for i, item in enumerate(todos, 1):
    print(f"{i}. [{'x' if item['done'] else ' '}] {item['task']}")
FILE.write_text(json.dumps(todos, indent=2))
