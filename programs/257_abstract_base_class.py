from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        ...

class Card(Payment):
    def pay(self, amount):
        return f"Paid {amount} by card"

class Cash(Payment):
    def pay(self, amount):
        return f"Paid {amount} in cash"

for method in (Card(), Cash()):
    print(method.pay(100))

try:
    Payment()
except TypeError as error:
    print("Cannot instantiate:", error)
