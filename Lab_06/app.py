"""Application interface for laboratory work 6."""

from core import make_multiplier, retry, timed


def run() -> None:
    """Run the demonstration of closures and decorators."""
    triple = make_multiplier(3)
    print("Triple:", triple(7))

    @timed
    def calculate() -> int:
        return triple(7)

    print("Timed result:", calculate())

    @retry(attempts=3)
    def reliable_result() -> str:
        return "completed"

    print("Retry result:", reliable_result())
