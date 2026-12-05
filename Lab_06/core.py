"""Pure closure and decorator utilities for laboratory work 6."""

from collections.abc import Callable
from functools import wraps
from time import perf_counter, sleep
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def make_multiplier(factor: int) -> Callable[[int], int]:
    """Create a closure that multiplies an integer by factor."""
    return lambda value: value * factor


def timed(function: Callable[P, R]) -> Callable[P, R]:
    """Print the execution time of a function and return its result."""
    @wraps(function)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = perf_counter()
        result = function(*args, **kwargs)
        elapsed = perf_counter() - start
        print(f"{function.__name__}: {elapsed:.6f}s")
        return result
    return wrapper


def retry(attempts: int, delay: float = 0) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Retry a function up to attempts times when it raises an exception."""
    if attempts < 1 or delay < 0:
        raise ValueError("attempts must be positive and delay non-negative")

    def decorate(function: Callable[P, R]) -> Callable[P, R]:
        @wraps(function)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(attempts):
                try:
                    return function(*args, **kwargs)
                except Exception:
                    if attempt == attempts - 1:
                        raise
                    if delay:
                        sleep(delay)
            raise RuntimeError("unreachable")
        return wrapper
    return decorate
