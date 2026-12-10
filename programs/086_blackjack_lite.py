import random

def draw():
    return min(random.randint(1, 13), 10)

player = [draw(), draw()]
dealer = [draw(), draw()]

while sum(player) < 21 and input(f"Hand {player} = {sum(player)}. Hit? (y/n) ") == "y":
    player.append(draw())

while sum(dealer) < 17:
    dealer.append(draw())

p, d = sum(player), sum(dealer)
print(f"You: {p}  Dealer: {d}")
if p > 21 or (d <= 21 and d >= p):
    print("Dealer wins")
else:
    print("You win!")
