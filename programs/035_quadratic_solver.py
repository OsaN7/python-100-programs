import cmath

a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
d = cmath.sqrt(b * b - 4 * a * c)
print("x1 =", (-b + d) / (2 * a))
print("x2 =", (-b - d) / (2 * a))
