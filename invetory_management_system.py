inventory = []
MAX_CAPACITY = 100

def insert_product():
    if len(inventory) >= MAX_CAPACITY:
        print("Error: Inventory capacity exceeded!")
        return

    sku = input("Enter SKU: ").strip()

    for item in inventory:
        if item['sku'] == sku:
            print("Product with this SKU already exists!")
            choice = input("Do you want to update quantity? (y/n): ").lower()
            if choice == 'y':
                try:
                    qty = int(input("Enter new quantity: "))
                    if qty <= 0:
                        print("Quantity must be positive.")
                        return
                    item['quantity'] = qty
                    print("Quantity updated successfully.")
                except ValueError:
                    print("Invalid input. Quantity must be a number.")
                return

    name = input("Enter Product Name: ").strip()
    if not name:
        print("Error: Product name cannot be empty.")
        return

    try:
        quantity = int(input("Enter Quantity: "))
        if quantity <= 0:
            print("Error: Quantity must be positive.")
            return
    except ValueError:
        print("Invalid input. Quantity must be a number.")
        return

    product = {'sku': sku, 'name': name, 'quantity': quantity}
    inventory.append(product)
    print("Product inserted successfully.")

def search_by_sku():
    sku = input("Enter SKU to search: ")
    for item in inventory:
        if item['sku'] == sku:
            print(f"Product Found -> SKU: {item['sku']}, Name: {item['name']}, Quantity: {item['quantity']}")
            return
    print("Product not found.")

def search_by_name():
    name = input("Enter Product Name to search: ")
    for item in inventory:
        if item['name'].lower() == name.lower():
            print(f"Product Found -> SKU: {item['sku']}, Name: {item['name']}, Quantity: {item['quantity']}")
            return
    print("Product not found.")

def delete_product():
    sku = input("Enter SKU to delete: ")
    for item in inventory:
        if item['sku'] == sku:
            inventory.remove(item)
            print(f"Product {item['name']} removed successfully.")
            return
    print("Product not found.")

def display_inventory():
    if not inventory:
        print("Inventory is empty.")
        return
    print("\nCurrent Inventory:")
    print("SKU\t\tProduct Name\t\tQuantity")
    print("---")
    for item in inventory:
        print(f"{item['sku']}\t\t{item['name']}\t\t{item['quantity']}")
    print()

def total_and_avg_stock():
    if not inventory:
        print("Total Stock = 0, Average Stock = 0")
        return
    total = sum(item['quantity'] for item in inventory)
    avg = total / len(inventory)
    print(f"Total Stock: {total}")
    print(f"Average Stock: {avg:.2f}")

def max_stock_item():
    if not inventory:
        print("Inventory is empty.")
        return
    max_item = max(inventory, key=lambda x: x['quantity'])
    print(f"Item with Maximum Stock > {max_item['name']} ({max_item['quantity']})")

def main():
    while True:
        print("\nInventory Stock Manager")
        print("1. Insert New Product")
        print("2. Display Inventory")
        print("3. Search by SKU")
        print("4. Search by Name")
        print("5. Delete Product")
        print("6. Total & Average Stock")
        print("7. Item with Maximum Stock")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")
        if choice == '1':
            insert_product()
        elif choice == '2':
            display_inventory()
        elif choice == '3':
            search_by_sku()
        elif choice == '4':
            search_by_name()
        elif choice == '5':
            delete_product()
        elif choice == '6':
            total_and_avg_stock()
        elif choice == '7':
            max_stock_item()
        elif choice == '8':
            print("Exiting Inventory Manager.")
            break
        else:
            print("Invalid choice. Please select from 1 to 8.")

if __name__ == "__main__":
    main()