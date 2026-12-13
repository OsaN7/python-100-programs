import random

random.seed(1)

def play(switch):
    prize, pick = random.randrange(3), random.randrange(3)
    opened = next(d for d in range(3) if d != pick and d != prize)
    if switch:
        pick = next(d for d in range(3) if d != pick and d != opened)
    return pick == prize

games = 10_000
for switch in (False, True):
    wins = sum(play(switch) for _ in range(games))
    print(f"{'Switch' if switch else 'Stay  '}: {wins / games:.1%}")
