rooms = {
    "hall": {"text": "A dusty hall. Doors lead north and east.", "exits": {"north": "library", "east": "kitchen"}},
    "library": {"text": "Shelves of old books. A door leads south.", "exits": {"south": "hall"}},
    "kitchen": {"text": "A cold kitchen. You see a golden key! The hall is west.", "exits": {"west": "hall"}},
}

room, has_key = "hall", False
print("Commands: go <direction>, take key, look, quit")
while True:
    print("\n" + rooms[room]["text"])
    command = input("> ").strip().lower()
    if command == "quit":
        break
    if command == "look":
        continue
    if command == "take key" and room == "kitchen":
        has_key = True
        print("You take the key. You win!")
        break
    if command.startswith("go "):
        direction = command[3:]
        if direction in rooms[room]["exits"]:
            room = rooms[room]["exits"][direction]
        else:
            print("You can't go that way.")
    else:
        print("I don't understand.")
