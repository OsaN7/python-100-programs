from datetime import date

def fine(due, returned, per_day=5, cap=200):
    late_days = (returned - due).days
    return min(max(late_days, 0) * per_day, cap)

due = date(2026, 1, 10)
for returned in (date(2026, 1, 8), date(2026, 1, 12), date(2026, 3, 1)):
    print(returned, fine(due, returned))
