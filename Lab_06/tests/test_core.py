import pytest

from core import make_multiplier, retry


def test_make_multiplier_closes_over_factor() -> None:
    assert make_multiplier(4)(3) == 12


def test_retry_repeats_until_success() -> None:
    calls = []

    @retry(3)
    def flaky() -> str:
        calls.append(1)
        if len(calls) < 2:
            raise RuntimeError("try again")
        return "ok"

    assert flaky() == "ok"
    assert len(calls) == 2


def test_retry_raises_after_last_attempt() -> None:
    @retry(2)
    def always_fails() -> None:
        raise RuntimeError("failure")

    with pytest.raises(RuntimeError, match="failure"):
        always_fails()
