def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = extended_gcd(b, a % b)
    return g, y, x - (a // b) * y

g, x, y = extended_gcd(240, 46)
print(f"gcd = {g}, x = {x}, y = {y}")
print(f"240*{x} + 46*{y} = {240 * x + 46 * y}")
