questions = [
    ("Capital of France?", "paris"),
    ("2 + 2 * 3 = ?", "8"),
    ("Language this file is written in?", "python"),
]

score = 0
for question, answer in questions:
    if input(question + " ").strip().lower() == answer:
        print("Correct!")
        score += 1
    else:
        print("Wrong, it was", answer)
print(f"Score: {score}/{len(questions)}")
