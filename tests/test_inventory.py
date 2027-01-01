import pytest

from src.inventory import Inventory, OutOfStock


# Fixtures

@pytest.fixture
def inv():
    return Inventory()


@pytest.fixture
def stocked(inv):
    inv.add_stock("WIDGET", 10)
    return inv


# Stock tests

def test_new_inventory_knows_nothing(inv):
    assert inv.available("WIDGET") == 0


def test_add_stock_accumulates_and_returns_on_hand(inv):
    assert inv.add_stock("WIDGET", 5) == 5
    assert inv.add_stock("WIDGET", 3) == 8
    assert inv.available("WIDGET") == 8


@pytest.mark.parametrize(
    "qty", [0, -1],
    ids=["zero", "negative"]
)
def test_add_stock_rejects_non_positive(inv, qty):
    with pytest.raises(ValueError):
        inv.add_stock("WIDGET", qty)


# Reservation tests

def test_reserve_holds_units_back_from_available(stocked):
    stocked.reserve("WIDGET", 4)

    assert stocked.available("WIDGET") == 6


def test_reservation_ids_are_unique(stocked):
    first = stocked.reserve("WIDGET", 1)
    second = stocked.reserve("WIDGET", 1)

    assert isinstance(first, str)
    assert isinstance(second, str)
    assert first != second


def test_reserving_the_last_unit_is_allowed(stocked):
    stocked.reserve("WIDGET", 10)

    assert stocked.available("WIDGET") == 0


def test_over_reserving_raises_out_of_stock(stocked):
    stocked.reserve("WIDGET", 10)

    with pytest.raises(OutOfStock):
        stocked.reserve("WIDGET", 1)


def test_reserving_an_unknown_sku_raises_out_of_stock(inv):
    with pytest.raises(OutOfStock):
        inv.reserve("GHOST", 1)


@pytest.mark.parametrize(
    "qty", [0, -2],
    ids=["zero", "negative"]
)
def test_reserve_rejects_non_positive(stocked, qty):
    with pytest.raises(ValueError):
        stocked.reserve("WIDGET", qty)


# Release tests

def test_release_puts_units_back(stocked):
    rid = stocked.reserve("WIDGET", 4)

    stocked.release(rid)

    assert stocked.available("WIDGET") == 10


# Commit tests

def test_commit_consumes_stock_permanently(stocked):
    rid = stocked.reserve("WIDGET", 4)

    stocked.commit(rid)

    assert stocked.available("WIDGET") == 6
    assert stocked.add_stock("WIDGET", 1) == 7


# Reservation settlement tests

@pytest.mark.parametrize(
    "first_action, second_action",
    [
        ("release", "release"),
        ("release", "commit"),
        ("commit", "release"),
        ("commit", "commit"),
    ],
    ids=[
        "release-release",
        "release-commit",
        "commit-release",
        "commit-commit",
    ],
)
def test_reservation_can_only_be_settled_once(
    stocked, first_action, second_action
):
    rid = stocked.reserve("WIDGET", 2)

    getattr(stocked, first_action)(rid)

    with pytest.raises(KeyError):
        getattr(stocked, second_action)(rid)


@pytest.mark.parametrize(
    "action", ["release", "commit"]
)
def test_unknown_reservation_id_raises(inv, action):
    with pytest.raises(KeyError):
        getattr(inv, action)("RES-9999")


# Multiple reservation tests

def test_reservations_do_not_interfere(stocked):
    first = stocked.reserve("WIDGET", 3)
    second = stocked.reserve("WIDGET", 3)

    stocked.release(first)

    assert stocked.available("WIDGET") == 7

    stocked.commit(second)

    assert stocked.available("WIDGET") == 7


# Additional tests

def test_different_skus_are_independent(inv):
    inv.add_stock("PHONE", 10)
    inv.add_stock("LAPTOP", 5)

    inv.reserve("PHONE", 4)

    assert inv.available("PHONE") == 6
    assert inv.available("LAPTOP") == 5


def test_add_stock_returns_on_hand_not_available(stocked):
    stocked.reserve("WIDGET", 4)

    assert stocked.add_stock("WIDGET", 2) == 12
    assert stocked.available("WIDGET") == 8


def test_failed_reservation_does_not_change_stock(stocked):
    with pytest.raises(OutOfStock):
        stocked.reserve("WIDGET", 11)

    assert stocked.available("WIDGET") == 10


def test_release_does_not_reduce_on_hand(stocked):
    rid = stocked.reserve("WIDGET", 4)

    stocked.release(rid)

    assert stocked.add_stock("WIDGET", 1) == 11