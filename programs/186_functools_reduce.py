from functools import reduce

numbers = [1, 2, 3, 4, 5]
print("Product:", reduce(lambda a, b: a * b, numbers))
print("Flattened:", reduce(lambda a, b: a + b, [[1], [2, 3], [4]], []))

def compose(*funcs):
    return reduce(lambda f, g: lambda x: g(f(x)), funcs)

add_then_double = compose(lambda x: x + 1, lambda x: x * 2)
print("(5 + 1) * 2 =", add_then_double(5))
