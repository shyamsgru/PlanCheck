from src.models import Activity

lecture = Activity(
    name="software engineering",
    duration=90,
    location="Campus",
    earliest_start=540,
    deadline=720,
    fixed_start=540,
    priority=5
)
lecture = Activity(
    name="software engineering_2",
    duration=90,
    location="Campus",
    earliest_start=540,
    deadline=720,
    fixed_start=540,
    priority=5
)
print(lecture)