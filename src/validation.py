from src.models import Activity


def validate_activity(activity: Activity):

    errors = []

    if not isinstance(activity.name, str) or not activity.name.strip():
        errors.append("Activity name cannot be empty.")

    duration_valid = (
        isinstance(activity.duration, int)
        and not isinstance(activity.duration, bool)
        and activity.duration > 0
    )
    if not duration_valid:
        errors.append("Duration must be greater than zero.")

    priority_valid = (
        isinstance(activity.priority, int)
        and not isinstance(activity.priority, bool)
        and activity.priority >= 1
    )
    if not priority_valid:
        errors.append("Priority must be at least 1.")

    time_fields = {
        "earliest_start": activity.earliest_start,
        "deadline": activity.deadline,
        "preferred_start": activity.preferred_start,
        "fixed_start": activity.fixed_start
    }

    for field, value in time_fields.items():
        if value is not None and (
            isinstance(value, bool)
            or not isinstance(value, int)
            or not (0 <= value <= 1439)
        ):
            errors.append(f"{field} must be between 0 and 1439.")

    if (
        activity.earliest_start is not None
        and activity.deadline is not None
        and isinstance(activity.earliest_start, int)
        and not isinstance(activity.earliest_start, bool)
        and isinstance(activity.deadline, int)
        and not isinstance(activity.deadline, bool)
        and activity.earliest_start > activity.deadline
    ):
        errors.append("Earliest start cannot be after deadline.")

    if (
        activity.fixed_start is not None
        and activity.earliest_start is not None
        and isinstance(activity.fixed_start, int)
        and not isinstance(activity.fixed_start, bool)
        and isinstance(activity.earliest_start, int)
        and not isinstance(activity.earliest_start, bool)
        and activity.fixed_start < activity.earliest_start
    ):
        errors.append("Fixed start violates earliest start.")

    if (
        activity.fixed_start is not None
        and activity.deadline is not None
        and isinstance(activity.fixed_start, int)
        and not isinstance(activity.fixed_start, bool)
        and isinstance(activity.deadline, int)
        and not isinstance(activity.deadline, bool)
        and duration_valid
        and activity.fixed_start + activity.duration > activity.deadline
    ):
        errors.append("Fixed activity cannot finish before deadline.")

    return errors
