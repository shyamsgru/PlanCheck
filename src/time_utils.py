
import re


def time_to_minutes(value):
    """Convert integer minutes or HH:MM into integer minutes."""

    if isinstance(value, bool):
        raise ValueError("Invalid time value.")

    if isinstance(value, int):
        if not 0 <= value <= 1439:
            raise ValueError("Time must be between 0 and 1439.")
        return value

    if isinstance(value, str):
        if re.fullmatch(r"\d{2}:\d{2}", value) is None:
            raise ValueError(f"Invalid time '{value}'. Use HH:MM format.")
        try:
            hours, minutes = map(int, value.split(":"))

            if not (0 <= hours <= 23):
                raise ValueError("Invalid hour.")

            if not (0 <= minutes <= 59):
                raise ValueError("Invalid minutes.")

            return hours * 60 + minutes

        except ValueError as error:
            raise ValueError(
                f"Invalid time '{value}'. Use HH:MM format."
            ) from error

    raise TypeError("Time must be an integer or HH:MM string.")


def duration_to_minutes(value):
    """Convert integer minutes or HH:MM duration into minutes."""

    if isinstance(value, bool):
        raise ValueError("Invalid duration.")

    if isinstance(value, int):
        if value <= 0:
            raise ValueError("Duration must be greater than zero.")
        return value

    if isinstance(value, str):
        if re.fullmatch(r"\d+:\d{2}", value) is None:
            raise ValueError(
                f"Invalid duration '{value}'. Use HH:MM format."
            )
        try:
            hours, minutes = map(int, value.split(":"))

            if hours < 0 or not (0 <= minutes <= 59):
                raise ValueError("Invalid duration.")

            total = hours * 60 + minutes

            if total <= 0:
                raise ValueError("Duration must be greater than zero.")

            return total

        except ValueError as error:
            raise ValueError(
                f"Invalid duration '{value}'. Use HH:MM format."
            ) from error

    raise TypeError("Duration must be an integer or HH:MM string.")


def minutes_to_time(total_minutes):
    """Convert minutes into HH:MM format."""

    if isinstance(total_minutes, bool) or not isinstance(total_minutes, int) or not (
        0 <= total_minutes <= 1439
    ):
        raise ValueError("Invalid time value.")

    hours = total_minutes // 60
    minutes = total_minutes % 60

    return f"{hours:02d}:{minutes:02d}"
