import random
import time

length = 3
while True:
    digits = "".join(random.choice("0123456789") for _ in range(length))
    print("Remember:", digits)
    time.sleep(2)
    print("\n" * 40)
    if input("Type the number: ") != digits:
        print(f"Wrong! It was {digits}. You reached level {length - 2}.")
        break
    length += 1
