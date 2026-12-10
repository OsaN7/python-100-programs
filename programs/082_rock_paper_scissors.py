import random

beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
player = input("rock, paper or scissors? ").lower()
computer = random.choice(list(beats))
print("Computer chose", computer)
if player == computer:
    print("Draw")
elif beats.get(player) == computer:
    print("You win!")
else:
    print("You lose.")
