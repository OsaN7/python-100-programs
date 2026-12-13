import math

n = int(input("Compute n! for n = "))
digits = str(math.factorial(n))
print(f"{n}! has {len(digits)} digits")
print("Digit sum:", sum(int(d) for d in digits))
