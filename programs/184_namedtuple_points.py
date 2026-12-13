from collections import namedtuple
from math import dist

Point = namedtuple("Point", "x y")
a, b = Point(0, 0), Point(3, 4)
print(a, b)
print("Distance:", dist(a, b))
print("Moved:", b._replace(x=10))
print("As dict:", b._asdict())
