numbers = [int(x) for x in input("Enter numbers: ").split()]
unique = sorted(set(numbers))
print(unique[-2] if len(unique) > 1 else "Not enough distinct numbers")
