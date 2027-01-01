RATES = {"IN": 40.0, "US": 120.0, "UK": 110.0, "AU": 150.0}

FREE_SHIPPING_THRESHOLD = 2000.0


def shipping_cost(country, order_value, weight_kg, express=False):
    """Return shipping cost in INR."""

    if country not in RATES:
        raise ValueError(f"unsupported country: {country}")

    if order_value < 0 or weight_kg <= 0:
        raise ValueError("invalid order")

    if order_value >= FREE_SHIPPING_THRESHOLD and not express:
        return 0.0

    base = RATES[country]

    surcharge = max(0.0, weight_kg - 1.0) * 25.0

    cost = base + surcharge

    if express:
        cost *= 1.75

    return round(cost, 2)