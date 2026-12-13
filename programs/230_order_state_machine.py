ALLOWED = {
    "created": {"paid", "cancelled"},
    "paid": {"shipped", "refunded"},
    "shipped": {"delivered"},
    "delivered": set(),
    "cancelled": set(),
    "refunded": set(),
}

class Order:
    def __init__(self):
        self.status = "created"
        self.history = ["created"]

    def move_to(self, new_status):
        if new_status not in ALLOWED[self.status]:
            raise ValueError(f"cannot go from {self.status} to {new_status}")
        self.status = new_status
        self.history.append(new_status)

order = Order()
for status in ("paid", "shipped", "delivered"):
    order.move_to(status)
print(" -> ".join(order.history))

try:
    order.move_to("paid")
except ValueError as error:
    print("Blocked:", error)
