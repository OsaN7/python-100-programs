inventory = {"apples": 10, "bananas": 5}

def add_stock(item, qty):
    inventory[item] = inventory.get(item, 0) + qty

def remove_stock(item, qty):
    if inventory.get(item, 0) < qty:
        print(f"Not enough {item}")
        return
    inventory[item] -= qty

add_stock("oranges", 8)
remove_stock("apples", 4)
remove_stock("bananas", 9)
print(inventory)
