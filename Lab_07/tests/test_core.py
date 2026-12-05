from core import add_tax, describe, product


def test_product_and_partial() -> None:
    assert product([2, 3, 4]) == 24
    assert add_tax(10) == 15


def test_singledispatch_describe() -> None:
    assert describe(42) == "integer: 42"
    assert describe("hello") == "text: hello"
