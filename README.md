# Car Parts and Accessories Shop Management System

This is a Python-based inventory management system for a car parts and accessories shop. The system allows tracking of stock items and prices, with special handling for navigation systems.

## Features

- Base stock item management with stock code, quantity, and price tracking
- Specialized navigation system item management
- CSV-based persistent storage
- Menu-driven interface
- VAT calculation (17.5%)
- Stock level management (max 100 units)
- Price management with and without VAT
- Comprehensive update functionality for all item properties
- Input validation and error handling

## Files

- `stock_item.py`: Base StockItem class implementation
- `nav_sys.py`: NavSys class extending StockItem for navigation systems
- `inventory_manager.py`: Main program with menu interface and CSV integration
- `test_stock_system.py`: Test file demonstrating usage of classes
- `inventory.csv`: Auto-generated CSV file for persistent storage

## Running the System

1. Run the main program:
   ```bash
   python inventory_manager.py
   ```

## Menu Options

1. Add new stock item
2. Add new navigation system
3. List all items
4. Increase stock
5. Sell stock
6. Update price
7. Remove item
8. Update item details
9. Exit

## Update Functionality

The system now includes a comprehensive update feature that allows you to modify:
- Stock code
- Quantity
- Price
- Brand (for navigation systems)

When updating:
- Leave any field blank to keep the current value
- Input validation ensures:
  - Stock codes are unique
  - Quantities are between 0 and 100
  - Prices are non-negative
  - Data types are correct (integers for quantity, floats for price)

## Class Structure

### StockItem
- Private variables: stock code, quantity, price
- Class variable: stock category
- Methods for stock management, price calculation, and information display

### NavSys (extends StockItem)
- Additional private variable: brand
- Overridden methods for stock name and description
- Enhanced string representation including brand information

### InventoryManager
- CSV file handling for persistent storage
- Comprehensive CRUD operations (Create, Read, Update, Delete)
- Input validation and error handling
- Automatic data persistence

## Data Persistence

The system uses a CSV file (`inventory.csv`) to store the inventory data. This file is automatically created when you add the first item and is updated after each operation that modifies the inventory.

## Error Handling

The system includes comprehensive error handling for:
- Invalid input types
- Out-of-range values
- Duplicate stock codes
- Non-existent items
- Invalid stock levels
- Negative prices
- Failed operations

## Limitations

- Maximum stock level: 100 units
- Minimum transaction amount: 1 unit
- Fixed VAT rate: 17.5%
- Stock codes must be unique
- Quantities and prices must be non-negative
