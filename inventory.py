inventory = {
    "laptop": {"price": 999.99, "quantity": 15},
    "mouse": {"price": 29.99, "quantity": 50},
    "keyboard": {"price": 49.99, "quantity": 30},
    "monitor": {"price": 199.99, "quantity": 20},
    "printer": {"price": 149.99, "quantity": 10},
    "mousepad": {"price": 9.99, "quantity": 50}
}

print("================== Inventory List ==================")
for item, details in inventory.items():
    print(f"{item.title():<15} | Price: ${details['price']:<10.2f} | Quantity: {details['quantity']:<5} | Total Value: ${details['price'] * details['quantity']:<10.2f}")

# look up a product and get its details
lookup_product = input("\nEnter a product name to look up: ").lower()
product = inventory.get(lookup_product)
if product:
    print(f"\nProduct: {lookup_product.title()}")
    print(f"Price: ${product['price']:.2f}")
    print(f"Quantity: {product['quantity']}")
    print(f"Total Value: ${product['price'] * product['quantity']:.2f}")
else:
    print(f"\nProduct '{lookup_product}' not found in inventory.")

# update inventory
update_product = input("\nEnter a product name to update quantity: ").lower()
if update_product in inventory:
    new_quantity = int(input(f"Enter new quantity for {update_product.title()}: "))
    inventory[update_product]['quantity'] = new_quantity
    print(f"\nUpdated {update_product.title()} quantity to {new_quantity}.")

# low stock set

low_stock_threshold = 10

low_stock_items = {}

for item, details in inventory.items():
    if details['quantity'] < low_stock_threshold:
        low_stock_items[item] = details

if low_stock_items:
    print("\n--- Low Stock Items ---")
    for item, details in low_stock_items.items():
        print(f"{item.title():<15} | Quantity: {details['quantity']}")