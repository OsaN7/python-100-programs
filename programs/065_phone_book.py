book = {}

while True:
    cmd = input("add / find / list / quit: ").strip().lower()
    if cmd == "add":
        name = input("Name: ")
        book[name] = input("Number: ")
    elif cmd == "find":
        name = input("Name: ")
        print(book.get(name, "Not found"))
    elif cmd == "list":
        for name, number in sorted(book.items()):
            print(f"{name}: {number}")
    elif cmd == "quit":
        break
