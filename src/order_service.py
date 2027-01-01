from dataclasses import dataclass, field


@dataclass
class Order:
    id: str
    items: dict[str, int] = field(default_factory=dict)
    status: str = "draft"


class OrderService:
    def __init__(self) -> None:
        self._orders: dict[str, Order] = {}
        self._next = 1

    def create(self) -> Order:
        oid = f"ORD-{self._next:04d}"
        self._next += 1
        order = Order(id=oid)
        self._orders[oid] = order
        return order

    def add_item(self, order_id: str, sku: str, qty: int = 1) -> Order:
        order = self.get(order_id)

        if order.status != "draft":
            raise ValueError("cannot modify a submitted order")

        if qty < 1:
            raise ValueError("qty must be at least 1")

        order.items[sku] = order.items.get(sku, 0) + qty
        return order

    def get(self, order_id: str) -> Order:
        if order_id not in self._orders:
            raise KeyError(order_id)

        return self._orders[order_id]

    def submit(self, order_id: str) -> Order:
        order = self.get(order_id)

        if not order.items:
            raise ValueError("cannot submit an empty order")

        order.status = "submitted"
        return order

    def count(self) -> int:
        return len(self._orders)