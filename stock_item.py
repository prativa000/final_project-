class StockItem:
    # Class variable shared by all instances
    _stock_category = 'Car accessories'
    MAX_STOCK = 100  # Added constant for maximum stock

    def __init__(self, stock_code: str, quantity: int, price: float):
        if not isinstance(quantity, int):
            raise ValueError("Quantity must be an integer")
        if not isinstance(price, (int, float)):
            raise ValueError("Price must be a number")
        if quantity > self.MAX_STOCK:
            raise ValueError(f"Initial quantity cannot exceed {self.MAX_STOCK} units")
        if quantity < 0:
            raise ValueError("Initial quantity cannot be negative")
        if price < 0:
            raise ValueError("Price cannot be negative")

        self._stock_code = stock_code
        self._quantity = quantity 
        self._price = price
        self._VAT_RATE = 17.5

    def getStockCode(self) -> str:
        return self._stock_code

    def getQuantity(self) -> int:
        return self._quantity

    def getPrice(self) -> float:
        return self._price

    def setPrice(self, price: float) -> None:
        if not isinstance(price, (int, float)):
            raise ValueError("Price must be a number")
        if price < 0:
            raise ValueError("Price cannot be negative")
        self._price = price

    def getStockName(self) -> str:
        return "Unknown Stock Name"

    def getStockDescription(self) -> str:
        return "Unknown Stock Description"

    def getStockCategory(self) -> str:
        return self._stock_category

    def increaseStock(self, amount: int) -> bool:
        if not isinstance(amount, int):
            print("Error: Amount must be an integer")
            return False

        if amount < 1:
            print("Error: Amount to increase must be greater than or equal to 1")
            return False

        new_quantity = self._quantity + amount
        if new_quantity > self.MAX_STOCK:
            print(f"Error: Cannot increase stock by {amount} units. Maximum stock limit is {self.MAX_STOCK} units.")
            print(f"Current stock: {self._quantity} units")
            print(f"Maximum amount you can add: {self.MAX_STOCK - self._quantity} units")
            return False

        self._quantity = new_quantity
        return True

    def sellStock(self, amount: int) -> bool:
        if not isinstance(amount, int):
            print("Error: Amount must be an integer")
            return False

        if amount < 1:
            print("Error: Amount to sell must be greater than or equal to 1")
            return False

        if amount > self._quantity:
            print(f"Error: Cannot sell {amount} units. Insufficient stock.")
            print(f"Current stock: {self._quantity} units")
            print(f"Maximum amount you can sell: {self._quantity} units")
            return False

        self._quantity -= amount
        return True

    def getVAT(self) -> float:
        return self._VAT_RATE

    def getPriceWithVAT(self) -> float:
        return self._price * (1 + self._VAT_RATE / 100)

    def __str__(self) -> str:
        return f"""Stock Category: {self.getStockCategory()}
Stock Type: {self.getStockName()}
Description: {self.getStockDescription()}
StockCode: {self.getStockCode()}
PriceWithoutVAT: {self.getPrice():.2f}
PriceWithVAT: {self.getPriceWithVAT():.2f}
Total unit in stock: {self.getQuantity()}"""
