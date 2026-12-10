n = float(input("Number: "))
guess = n / 2 or 1
for _ in range(20):
    guess = (guess + n / guess) / 2
print(f"sqrt({n}) is about {guess:.6f}")
