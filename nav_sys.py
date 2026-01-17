from stock_item import StockItem

class NavSys(StockItem):
    def __init__(self, stock_code: str, quantity: int, price: float, brand: str):
        super().__init__(stock_code, quantity, price)
        self._brand = brand

    def getBrand(self) -> str:
        return self._brand

    def getStockName(self) -> str:
        return "Navigation system"

    def getStockDescription(self) -> str:
        return "GeoVision Sat Nav"

    def __str__(self) -> str:
        base_str = super().__str__()
        return f"{base_str}\nBrand: {self.getBrand()}"
