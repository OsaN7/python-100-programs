from math import gcd

a = int(input("First number: "))
b = int(input("Second number: "))
print(f"GCD: {gcd(a, b)}")
print(f"LCM: {a * b // gcd(a, b)}")
