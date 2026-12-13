def no_discount(total):
    return total

def ten_percent(total):
    return total * 0.9

def flat_fifty(total):
    return max(total - 50, 0)

class Checkout:
    def __init__(self, strategy):
        self.strategy = strategy

    def total(self, amount):
        return self.strategy(amount)

for strategy in (no_discount, ten_percent, flat_fifty):
    print(f"{strategy.__name__:12} {Checkout(strategy).total(200)}")
