import pytest

from src.models import Activity
from src.validation import validate_activity


def test_valid_activity():

    activity = Activity(
        name="Lecture",
        duration=90,
        earliest_start=540,
        deadline=720
    )

    assert validate_activity(activity) == []


def test_invalid_duration():

    activity = Activity(
        name="Lecture",
        duration=0
    )

    errors = validate_activity(activity)

    assert "Duration must be greater than zero." in errors


@pytest.mark.parametrize("name", [None, 123, "   "])
def test_invalid_activity_name_types(name):

    activity = Activity(
        name=name,
        duration=90
    )

    errors = validate_activity(activity)

    assert "Activity name cannot be empty." in errors