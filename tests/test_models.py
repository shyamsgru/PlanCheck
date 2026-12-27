from src.models import Activity


def test_activity_creation():

    activity = Activity(
        name="Lecture",
        duration=90,
        location="Campus"
    )

    assert activity.name == "Lecture"
    assert activity.duration == 90
    assert activity.location == "Campus"