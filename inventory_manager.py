import csv
import os
from typing import Dict, List, Tuple
from stock_item import StockItem
from nav_sys import NavSys

class InventoryManager:
    def __init__(self, csv_file: str = "inventory.csv"):
        self.csv_file = csv_file
        self.inventory: Dict[str, StockItem] = {}
        self.load_inventory()

    def validate_stock_code(self, stock_code: str) -> Tuple[bool, str]:
        """
        Validates a stock code for uniqueness and format.
        Returns (is_valid, error_message)
        """
        if not stock_code or not stock_code.strip():
            return False, "Stock code cannot be empty"

        if len(stock_code) < 2:
            return False, "Stock code must be at least 2 characters long"

        if stock_code in self.inventory:
            return False, f"Stock code '{stock_code}' already exists in database"

        return True, ""

    def load_inventory(self):
        if not os.path.exists(self.csv_file):
            return

        with open(self.csv_file, 'r', newline='') as file:
            reader = csv.DictReader(file)
            seen_codes = set()  # Track seen stock codes
            for row in reader:
                try:
                    stock_code = row['stock_code']

                    # Skip duplicate stock codes in CSV
                    if stock_code in seen_codes:
                        print(f"Warning: Duplicate stock code '{stock_code}' found in CSV. Skipping...")
                        continue

                    seen_codes.add(stock_code)

                    if row['type'] == 'NavSys':
                        item = NavSys(
                            stock_code,
                            int(row['quantity']),
                            float(row['price']),
                            row['brand']
                        )
                    else:
                        item = StockItem(
                            stock_code,
                            int(row['quantity']),
                            float(row['price'])
                        )
                    self.inventory[item.getStockCode()] = item
                except ValueError as e:
                    print(f"Error loading item {row['stock_code']}: {str(e)}")

    def save_inventory(self):
        with open(self.csv_file, 'w', newline='') as file:
            fieldnames = ['type', 'stock_code', 'quantity', 'price', 'brand']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for item in self.inventory.values():
                row = {
                    'type': item.__class__.__name__,
                    'stock_code': item.getStockCode(),
                    'quantity': item.getQuantity(),
                    'price': item.getPrice(),
                    'brand': item.getBrand() if isinstance(item, NavSys) else ''
                }
                writer.writerow(row)

    def add_item(self, item: StockItem) -> Tuple[bool, str]:
        is_valid, error_msg = self.validate_stock_code(item.getStockCode())
        if not is_valid:
            return False, error_msg

        self.inventory[item.getStockCode()] = item
        self.save_inventory()
        return True, "Item added successfully"

    def remove_item(self, stock_code: str) -> bool:
        if stock_code in self.inventory:
            del self.inventory[stock_code]
            self.save_inventory()
            return True
        return False

    def get_item(self, stock_code: str) -> StockItem:
        return self.inventory.get(stock_code)

    def list_all_items(self):
        if not self.inventory:
            print("\nNo items in inventory!")
            return
        for item in self.inventory.values():
            print("\n" + str(item))
            print("-" * 50)

    def update_item(self, stock_code: str, new_code: str = None, new_quantity: int = None,
                   new_price: float = None, new_brand: str = None) -> Tuple[bool, str]:
        item = self.get_item(stock_code)
        if not item:
            return False, "Item not found"

        try:
            if new_code and new_code != stock_code:
                # Validate new stock code
                is_valid, error_msg = self.validate_stock_code(new_code)
                if not is_valid:
                    return False, error_msg

                # Remove old key and add with new key
                self.inventory.pop(stock_code)
                item._stock_code = new_code
                self.inventory[new_code] = item

            if new_quantity is not None:
                if not isinstance(new_quantity, int):
                    return False, "Quantity must be an integer"
                if new_quantity > StockItem.MAX_STOCK:
                    return False, f"Stock cannot exceed {StockItem.MAX_STOCK} units"
                if new_quantity < 0:
                    return False, "Stock cannot be negative"
                item._quantity = new_quantity

            if new_price is not None:
                item.setPrice(new_price)

            if new_brand is not None and isinstance(item, NavSys):
                item._brand = new_brand

            self.save_inventory()
            return True, "Item updated successfully"

        except ValueError as e:
            return False, str(e)

def main_menu():
    manager = InventoryManager()

    while True:
        print("\n=== Car Parts and Accessories Shop Management System ===")
        print("1. Add new stock item")
        print("2. Add new navigation system")
        print("3. List all items")
        print("4. Increase stock")
        print("5. Sell stock")
        print("6. Update price")
        print("7. Remove item")
        print("8. Update item details")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ")

        if choice == '1':
            code = input("Enter stock code: ")
            is_valid, error_msg = manager.validate_stock_code(code)
            if not is_valid:
                print(f"\nError: {error_msg}")
                continue

            try:
                print(f"\nMaximum allowed stock: {StockItem.MAX_STOCK} units")
                qty = int(input(f"Enter quantity (1-{StockItem.MAX_STOCK}): "))
                if qty < 1:
                    print("\nError: Initial quantity must be at least 1!")
                    continue
                price = float(input("Enter price: "))
                item = StockItem(code, qty, price)
                success, message = manager.add_item(item)
                if success:
                    print(f"\n{message}!")
                    print(str(item))
                else:
                    print(f"\nError: {message}")
            except ValueError as e:
                print(f"\nError: {str(e)}")

        elif choice == '2':
            code = input("Enter stock code: ")
            is_valid, error_msg = manager.validate_stock_code(code)
            if not is_valid:
                print(f"\nError: {error_msg}")
                continue

            try:
                print(f"\nMaximum allowed stock: {StockItem.MAX_STOCK} units")
                qty = int(input(f"Enter quantity (1-{StockItem.MAX_STOCK}): "))
                if qty < 1:
                    print("\nError: Initial quantity must be at least 1!")
                    continue
                price = float(input("Enter price: "))
                brand = input("Enter brand: ")
                item = NavSys(code, qty, price, brand)
                success, message = manager.add_item(item)
                if success:
                    print(f"\n{message}!")
                    print(str(item))
                else:
                    print(f"\nError: {message}")
            except ValueError as e:
                print(f"\nError: {str(e)}")

        elif choice == '3':
            manager.list_all_items()

        elif choice == '4':
            code = input("Enter stock code: ")
            item = manager.get_item(code)
            if item:
                try:
                    current = item.getQuantity()
                    max_increase = StockItem.MAX_STOCK - current
                    print(f"\nCurrent stock: {current} units")
                    print(f"Maximum allowed stock: {StockItem.MAX_STOCK} units")
                    print(f"Maximum amount you can add: {max_increase} units")
                    if max_increase <= 0:
                        print("\nError: Cannot add more items. Stock is at maximum capacity!")
                        continue
                    amount = int(input("Enter amount to increase: "))
                    if item.increaseStock(amount):
                        manager.save_inventory()
                        print("\nStock increased successfully!")
                        print(str(item))
                except ValueError:
                    print("\nError: Amount must be a positive integer!")
            else:
                print("\nError: Item not found!")

        elif choice == '5':
            code = input("Enter stock code: ")
            item = manager.get_item(code)
            if item:
                try:
                    current = item.getQuantity()
                    print(f"\nCurrent stock: {current} units")
                    if current == 0:
                        print("\nError: No stock available to sell!")
                        continue
                    print(f"Maximum amount you can sell: {current} units")
                    amount = int(input("Enter amount to sell: "))
                    if item.sellStock(amount):
                        manager.save_inventory()
                        print("\nStock sold successfully!")
                        print(str(item))
                except ValueError:
                    print("\nError: Amount must be a positive integer!")
            else:
                print("\nError: Item not found!")

        elif choice == '6':
            code = input("Enter stock code: ")
            item = manager.get_item(code)
            if item:
                try:
                    current_price = item.getPrice()
                    print(f"\nCurrent price: £{current_price:.2f}")
                    price = float(input("Enter new price: "))
                    item.setPrice(price)
                    manager.save_inventory()
                    print("\nPrice updated successfully!")
                    print(str(item))
                except ValueError as e:
                    print(f"\nError: {str(e)}")
            else:
                print("\nError: Item not found!")

        elif choice == '7':
            code = input("Enter stock code: ")
            if manager.remove_item(code):
                print("\nItem removed successfully!")
            else:
                print("\nError: Item not found!")

        elif choice == '8':
            code = input("Enter stock code: ")
            item = manager.get_item(code)
            if not item:
                print("\nError: Item not found!")
                continue

            print("\nLeave blank to keep current value")
            try:
                new_code = input(f"Enter new stock code (current: {item.getStockCode()}): ").strip()
                if new_code:
                    is_valid, error_msg = manager.validate_stock_code(new_code)
                    if not is_valid:
                        print(f"\nError: {error_msg}")
                        continue
                new_code = new_code if new_code else None

                current_qty = item.getQuantity()
                print(f"Current quantity: {current_qty} units")
                print(f"Maximum allowed: {StockItem.MAX_STOCK} units")
                qty_input = input("Enter new quantity: ").strip()
                new_quantity = int(qty_input) if qty_input else None

                current_price = item.getPrice()
                print(f"Current price: £{current_price:.2f}")
                price_input = input("Enter new price: ").strip()
                new_price = float(price_input) if price_input else None

                new_brand = None
                if isinstance(item, NavSys):
                    current_brand = item.getBrand()
                    print(f"Current brand: {current_brand}")
                    brand_input = input("Enter new brand: ").strip()
                    new_brand = brand_input if brand_input else None

                success, message = manager.update_item(code, new_code, new_quantity, new_price, new_brand)
                if success:
                    print(f"\n{message}!")
                    print(str(item))
                else:
                    print(f"\nError: {message}")

            except ValueError as e:
                print(f"\nError: {str(e)}")

        elif choice == '9':
            print("\nThank you for using the system. Goodbye!")
            break

        else:
            print("\nInvalid choice! Please try again.")

if __name__ == "__main__":
    main_menu()
