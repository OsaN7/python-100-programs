import random

secret = random.randint(1, 100)
tries = 0
while True:
    guess = int(input("Guess (1-100): "))
    tries += 1
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"Correct! You needed {tries} tries.")
        break
