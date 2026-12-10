grades = {"Asha": [90, 85, 92], "Bikash": [70, 65, 80], "Chandra": [55, 60, 58]}

def letter(avg):
    return "A" if avg >= 90 else "B" if avg >= 80 else "C" if avg >= 70 else "D" if avg >= 60 else "F"

for name, scores in grades.items():
    avg = sum(scores) / len(scores)
    print(f"{name}: {avg:.1f} ({letter(avg)})")
