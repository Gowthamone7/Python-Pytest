class OutOfStock(Exception):
    """Raised when a reservation cannot be satisfied."""


class Inventory:

    def __init__(self) -> None:
        self._stock: dict[str, int] = {}
        self._reservations: dict[str, tuple[str, int]] = {}
        self._next = 1

    def add_stock(self, sku: str, qty: int) -> int:
        if qty < 1:
            raise ValueError("qty must be at least 1")

        self._stock[sku] = self._stock.get(sku, 0) + qty

        return self._stock[sku]

    def available(self, sku: str) -> int:
        on_hand = self._stock.get(sku, 0)

        reserved = sum(
            qty
            for reserved_sku, qty in self._reservations.values()
            if reserved_sku == sku
        )

        return on_hand - reserved

    def reserve(self, sku: str, qty: int) -> str:
        if qty < 1:
            raise ValueError("qty must be at least 1")

        if qty > self.available(sku):
            raise OutOfStock(f"insufficient stock for {sku}")

        rid = f"RES-{self._next:04d}"
        self._next += 1

        self._reservations[rid] = (sku, qty)

        return rid

    def release(self, reservation_id: str) -> None:
        self._reservations.pop(reservation_id)

    def commit(self, reservation_id: str) -> None:
        sku, qty = self._reservations.pop(reservation_id)

        self._stock[sku] -= qty