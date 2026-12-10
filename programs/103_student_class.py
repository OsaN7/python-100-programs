class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    @property
    def average(self):
        return sum(self.grades) / len(self.grades)

    def __repr__(self):
        return f"Student({self.name!r}, avg={self.average:.1f})"

students = [Student("Asha", [90, 85]), Student("Bikash", [70, 95]), Student("Chandra", [60, 65])]
for s in sorted(students, key=lambda s: s.average, reverse=True):
    print(s)
