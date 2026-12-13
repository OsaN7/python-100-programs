import random

random.seed(8)

def play(teams):
    round_number = 1
    while len(teams) > 1:
        print(f"Round {round_number}")
        winners = []
        for a, b in zip(teams[::2], teams[1::2]):
            winner = random.choice((a, b))
            print(f"  {a} vs {b} -> {winner}")
            winners.append(winner)
        teams = winners
        round_number += 1
    print("Champion:", teams[0])

play(["Lions", "Tigers", "Bears", "Wolves", "Eagles", "Sharks", "Hawks", "Pandas"])
