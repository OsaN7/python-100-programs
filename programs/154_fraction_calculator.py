from fractions import Fraction

a = Fraction(input("First fraction (e.g. 1/3): "))
b = Fraction(input("Second fraction (e.g. 2/5): "))
print("Sum:       ", a + b)
print("Difference:", a - b)
print("Product:   ", a * b)
print("Quotient:  ", a / b if b else "undefined")
print("As decimal:", float(a + b))
