import calendar

print(calendar.month(2026, 1))
weekday = calendar.day_name[calendar.weekday(2026, 3, 14)]
print("2026-03-14 is a", weekday)
print("Leap years 2020-2030:", [y for y in range(2020, 2031) if calendar.isleap(y)])
