import random

random.seed(7)
TELLERS, MINUTES = 2, 60
queue, busy_until = [], [0] * TELLERS
served = max_queue = total_wait = 0

for minute in range(MINUTES):
    if random.random() < 0.6:
        queue.append((minute, random.randint(1, 4)))
    for i in range(TELLERS):
        if busy_until[i] <= minute and queue:
            arrived, service = queue.pop(0)
            busy_until[i] = minute + service
            total_wait += minute - arrived
            served += 1
    max_queue = max(max_queue, len(queue))

print(f"Customers served: {served}")
print(f"Longest queue: {max_queue}")
print(f"Average wait: {total_wait / served:.1f} minutes" if served else "Nobody came")
