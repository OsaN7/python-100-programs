scores = {"Asha": 62, "Bikash": 78, "Chandra": 85, "Dev": 91}
bonus = 100 - max(scores.values())
for name, score in scores.items():
    print(f"{name}: {score} -> {min(score + bonus, 100)}")
