import time

minutes = float(input("Focus minutes (default 25): ") or 25)
seconds = int(minutes * 60)
for remaining in range(seconds, 0, -1):
    print(f"\r{remaining // 60:02}:{remaining % 60:02} remaining", end="", flush=True)
    time.sleep(1)
print("\nTime is up! Take a 5 minute break.")
