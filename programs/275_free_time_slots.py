def free_slots(busy, start=9, end=17):
    free, cursor = [], start
    for s, e in sorted(busy):
        if s > cursor:
            free.append((cursor, s))
        cursor = max(cursor, e)
    if cursor < end:
        free.append((cursor, end))
    return free

print(free_slots([(10, 11), (13, 15), (14, 16)]))
