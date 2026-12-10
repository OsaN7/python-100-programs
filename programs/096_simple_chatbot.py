replies = {
    "hello": "Hi there!",
    "how are you": "I'm just a script, but I'm doing great.",
    "what is your name": "I'm PyBot.",
    "bye": "Goodbye!",
}

print("Chat with PyBot (type 'bye' to exit)")
while True:
    text = input("You: ").lower().strip()
    reply = next((r for key, r in replies.items() if key in text), "I don't understand yet.")
    print("PyBot:", reply)
    if "bye" in text:
        break
