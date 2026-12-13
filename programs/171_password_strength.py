import re

LABELS = ["Very weak", "Weak", "Fair", "Good", "Strong", "Excellent"]

def strength(password):
    checks = [
        len(password) >= 12,
        bool(re.search(r"[a-z]", password)),
        bool(re.search(r"[A-Z]", password)),
        bool(re.search(r"\d", password)),
        bool(re.search(r"[^\w\s]", password)),
    ]
    return LABELS[sum(checks)]

for pw in ["abc", "password1", "Tr1cky-Passw0rd!", "CorrectHorseBattery9!"]:
    print(f"{pw:25} {strength(pw)}")
