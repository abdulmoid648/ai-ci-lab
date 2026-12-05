def add_stock(stock, item, qty):
    """Add qty units of item to stock and return the updated stock dict."""
    if qty < 0:
        raise ValueError("Quantity to add cannot be negative")
    stock[item] = stock.get(item, 0) + qty
    return stock


def remove_stock(stock, item, qty):
    """Remove qty units of item from stock.

    Raises ValueError if qty is negative or exceeds the stock held.
    """
    if qty < 0:
        raise ValueError("Quantity to remove cannot be negative")
    available = stock.get(item, 0)
    if qty > available:
        raise ValueError(
            f"Insufficient stock for {item}: requested {qty}, available {available}"
        )
    stock[item] = available - qty
    return stock


def low_stock(stock, threshold):
    """Return a sorted list of items whose stock is strictly below threshold."""
    return sorted(item for item, qty in stock.items() if qty < threshold)
