def parse_orders(lines):
    """Turn lines like "1,pen,10,1.50" into a list of dicts
    with keys id, item, qty, price (correct types)."""
    _int = int
    _float = float
    return [
        {
            "id": _int(order_id),
            "item": item,
            "qty": _int(qty),
            "price": _float(price),
        }
        for order_id, item, qty, price in (line.split(",") for line in lines)
    ]


def order_total(order):
    """Return qty * price rounded to 2 decimals."""
    return round(order["qty"] * order["price"], 2)
