import random

words = ["python", "keyboard", "function", "software", "internet"]
word = random.choice(words)
letters = random.sample(word, len(word))
print("Unscramble:", "".join(letters))
print("Correct!" if input("Your answer: ").lower() == word else f"Nope, it was {word}")
