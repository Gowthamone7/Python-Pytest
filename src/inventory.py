class OutOfStock(Exception):
    """Raised when a reservation cannot be satisfied."""


class Inventory:

    def __init__(self) -> None:
        raise NotImplementedError

    def add_stock(self, sku: str, qty: int) -> int:
        raise NotImplementedError

    def available(self, sku: str) -> int:
        raise NotImplementedError

    def reserve(self, sku: str, qty: int) -> str:
        raise NotImplementedError

    def release(self, reservation_id: str) -> None:
        raise NotImplementedError

    def commit(self, reservation_id: str) -> None:
        raise NotImplementedError