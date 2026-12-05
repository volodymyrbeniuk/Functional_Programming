"""Application interface for laboratory work 7."""

from core import add_tax, describe, product


def run() -> None:
    """Run examples using functools and operator."""
    print(product([2, 3, 4]))
    print(add_tax(10))
    print(describe(42))
