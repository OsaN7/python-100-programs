class Library:
    def __init__(self):
        self.books = {}

    def add(self, title, copies=1):
        self.books[title] = self.books.get(title, 0) + copies

    def checkout(self, title):
        if self.books.get(title, 0) < 1:
            return False
        self.books[title] -= 1
        return True

    def give_back(self, title):
        self.books[title] = self.books.get(title, 0) + 1

    def available(self):
        return {t: n for t, n in self.books.items() if n > 0}

lib = Library()
lib.add("Dune", 2)
lib.add("Emma")
print(lib.checkout("Emma"), lib.checkout("Emma"))
lib.give_back("Emma")
print(lib.available())
