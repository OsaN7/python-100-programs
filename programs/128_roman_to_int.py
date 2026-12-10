def roman_to_int(s):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for current, nxt in zip(s, s[1:] + " "):
        v = values[current]
        total += -v if nxt in values and values[nxt] > v else v
    return total

print(roman_to_int("MCMXCIV"))
