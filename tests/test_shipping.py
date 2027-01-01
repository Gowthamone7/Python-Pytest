import pytest

from src.shipping import shipping_cost


# Valid shipping cost test cases

@pytest.mark.parametrize(
    ("country", "value", "weight", "express", "expected"),
    [
        ("IN", 500, 0.5, False, 40.0),
        ("US", 500, 0.5, False, 120.0),
        ("UK", 500, 0.5, False, 110.0),
        ("AU", 500, 0.5, False, 150.0),
        ("IN", 500, 3.0, False, 90.0),
        ("US", 500, 0.5, True, 210.0),
        ("IN", 2000, 1.0, False, 0.0),
        ("US", 5000, 1.0, False, 0.0),
        ("IN", 5000, 1.0, True, 70.0),
    ],
    ids=[
        "IN-standard-light",
        "US-standard-light",
        "UK-standard-light",
        "AU-standard-light",
        "IN-standard-heavy-surcharge",
        "US-express-light",
        "free-at-threshold",
        "free-above-threshold",
        "express-is-never-free",
    ],
)
def test_shipping_cost(country, value, weight, express, expected):
    assert shipping_cost(
        country, value, weight, express=express
    ) == pytest.approx(expected)


# Invalid shipping cost test cases

@pytest.mark.parametrize(
    ("country", "value", "weight", "message"),
    [
        ("ZZ", 500, 1.0, "unsupported country"),
        ("IN", 500, 0, "invalid order"),
        ("IN", -1, 1.0, "invalid order"),
    ],
    ids=[
        "unknown-country",
        "zero-weight",
        "negative-value",
    ],
)
def test_shipping_cost_rejects_invalid_input(
    country, value, weight, message
):
    with pytest.raises(ValueError, match=message):
        shipping_cost(country, value, weight)