from datetime import date, timedelta

def plan(topics, start, days_per_topic=2):
    day = start
    for topic in topics:
        end = day + timedelta(days=days_per_topic - 1)
        print(f"{day:%a %d %b} - {end:%a %d %b}: {topic}")
        day = end + timedelta(days=1)

plan(["Strings", "Lists", "Dicts", "Functions", "Classes"], date(2026, 1, 5))
