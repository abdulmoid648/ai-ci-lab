import pytest
from app.inventory import add_stock, low_stock, remove_stock


@pytest.mark.core
def test_add_stock_new_item():
    stock = {}
    add_stock(stock, "pen", 10)
    assert stock["pen"] == 10


@pytest.mark.core
def test_add_stock_existing_item():
    stock = {"pen": 5}
    add_stock(stock, "pen", 7)
    assert stock["pen"] == 12


@pytest.mark.core
def test_remove_stock_valid():
    stock = {"book": 10}
    remove_stock(stock, "book", 4)
    assert stock["book"] == 6


@pytest.mark.core
def test_low_stock_filters_items():
    stock = {"pen": 2, "book": 5, "eraser": 0, "marker": 12}
    assert low_stock(stock, 5) == ["eraser", "pen"]


def test_remove_stock_exceeds_held_raises():
    stock = {"pen": 3}
    with pytest.raises(ValueError):
        remove_stock(stock, "pen", 5)


def test_remove_stock_missing_item_raises():
    stock = {"pen": 3}
    with pytest.raises(ValueError):
        remove_stock(stock, "notebook", 1)


def test_negative_quantity_raises():
    stock = {"pen": 5}
    with pytest.raises(ValueError):
        add_stock(stock, "pen", -2)
    with pytest.raises(ValueError):
        remove_stock(stock, "pen", -1)
