import pytest

from src.time_utils import (
    time_to_minutes,
    minutes_to_time
)


def test_time_conversion():
    assert time_to_minutes("09:00") == 540


def test_minutes_conversion():
    assert minutes_to_time(540) == "09:00"


def test_invalid_time():
    with pytest.raises(ValueError):
        time_to_minutes("25:00")
        