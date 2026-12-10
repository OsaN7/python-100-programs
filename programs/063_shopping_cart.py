cart = []

def add(name, price, qty=1):
    cart.append({"name": name, "price": price, "qty": qty})

add("Notebook", 2.50, 3)
add("Pen", 0.75, 10)
add("Backpack", 25.00)

for item in cart:
    print(f"{item['name']:10} {item['qty']} x {item['price']:.2f}")
print(f"Total: {sum(i['price'] * i['qty'] for i in cart):.2f}")
