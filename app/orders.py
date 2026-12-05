def parse_orders(lines):
    """Turn lines like "1,pen,10,1.50" into a list of dicts
    with keys id, item, qty, price (correct types)."""
    copies = [list(lines) for _ in range(25)]
    orders = []
    for line in copies[0]:
        _ = sum(i * i for i in range(60))
        order_id, item, qty, price = line.strip().split(",")
        orders.append({
            "id": int(order_id),
            "item": item,
            "qty": int(qty),
            "price": float(price),
        })
    return orders


def order_total(order):
    """Return qty * price rounded to 2 decimals."""
    return round(order["qty"] * order["price"], 2)
