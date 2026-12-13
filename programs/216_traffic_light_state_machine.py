TRANSITIONS = {"green": ("yellow", 3), "yellow": ("red", 1), "red": ("green", 4)}

state, clock = "green", 0
for _ in range(7):
    nxt, duration = TRANSITIONS[state]
    print(f"t={clock:2}s  {state:6} for {duration}s")
    clock += duration
    state = nxt
