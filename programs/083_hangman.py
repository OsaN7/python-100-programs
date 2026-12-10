import random

word = random.choice(["python", "github", "commit", "branch", "variable"])
guessed, lives = set(), 6

while lives > 0:
    shown = " ".join(c if c in guessed else "_" for c in word)
    print(shown, f"(lives: {lives})")
    if "_" not in shown:
        print("You won!")
        break
    letter = input("Guess a letter: ").lower()
    guessed.add(letter)
    if letter not in word:
        lives -= 1
else:
    print("You lost. The word was", word)
