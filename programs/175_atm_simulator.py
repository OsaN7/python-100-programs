class ATM:
    def __init__(self, pin, balance):
        self._pin = pin
        self.balance = balance

    def check_pin(self, pin):
        return pin == self._pin

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True

atm = ATM("1234", 500)
if not atm.check_pin(input("PIN: ")):
    print("Wrong PIN.")
else:
    while True:
        choice = input("balance / withdraw / quit: ").strip().lower()
        if choice == "balance":
            print("Balance:", atm.balance)
        elif choice == "withdraw":
            ok = atm.withdraw(float(input("Amount: ")))
            print("Done." if ok else "Invalid amount or insufficient funds.")
        elif choice == "quit":
            break
