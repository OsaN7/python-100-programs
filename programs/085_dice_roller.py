import random

sides = int(input("Sides on the die: "))
count = int(input("How many dice? "))
rolls = [random.randint(1, sides) for _ in range(count)]
print(rolls, "Total:", sum(rolls))
