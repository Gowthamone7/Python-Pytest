import pytest

from src.order_service import OrderService


# FIX: Removed global mutable service object.
# FIX: Changed module-scoped fixture to function scope.

@pytest.fixture
def service():
    return OrderService()


def test_create_returns_draft_order(service):
    order = service.create()

    # FIX: Removed dependency on shared order ID state.
    assert order.id.startswith("ORD-")
    assert order.status == "draft"
    assert order.items == {}


def test_add_item_increases_quantity(service):
    order = service.create()

    service.add_item(order.id, "SKU-1", 2)
    service.add_item(order.id, "SKU-1", 3)

    assert order.items["SKU-1"] == 5


def test_count_reflects_created_orders(service):

    # FIX: Create independent test data instead of
    # relying on orders created by previous tests.

    assert service.count() == 0

    service.create()
    service.create()

    assert service.count() == 2


def test_submit_sets_status(service):
    order = service.create()

    service.add_item(order.id, "SKU-9")

    assert service.submit(order.id).status == "submitted"


def test_submitted_order_is_locked(service):

    # FIX: Create and submit an order within this test
    # instead of relying on another test.

    order = service.create()
    service.add_item(order.id, "SKU-9")
    service.submit(order.id)

    # FIX: Replace try/except/pass with pytest.raises
    # to prevent false-positive results.

    with pytest.raises(
        ValueError,
        match="cannot modify a submitted order"
    ):
        service.add_item(order.id, "SKU-2")


def test_empty_order_cannot_be_submitted(service):
    order = service.create()

    # FIX: Assert the expected ValueError.

    with pytest.raises(
        ValueError,
        match="cannot submit an empty order"
    ):
        service.submit(order.id)


def test_order_ids_are_sequential(service):

    # FIX: Removed unnecessary time.sleep(2).
    # Order IDs depend on a counter, not time.

    first = service.create()
    second = service.create()

    assert (first.id, second.id) == (
        "ORD-0001",
        "ORD-0002"
    )


def test_unknown_order_lookup(service):

    # FIX: Assert the expected KeyError.

    with pytest.raises(KeyError):
        service.get("NOPE")


@pytest.mark.parametrize("qty", [0, -1])
def test_add_item_rejects_non_positive_quantity(service, qty):
    order = service.create()

    with pytest.raises(
        ValueError,
        match="qty must be at least 1"
    ):
        service.add_item(order.id, "SKU-1", qty)


def test_order_service_has_no_external_dependencies(service):

    # FIX: Removed the real network request.
    # OrderService is an in-memory application and
    # does not require an external health endpoint.

    order = service.create()
    service.add_item(order.id, "SKU-1")

    assert service.get(order.id) is order