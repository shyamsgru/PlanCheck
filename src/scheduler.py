
from dataclasses import replace

from z3 import If, Int, Optimize, sat, unsat

from src.models import Activity
from src.validation import validate_activity
from src.time_utils import time_to_minutes, duration_to_minutes, minutes_to_time


def generate_schedule(activities):

    solver = Optimize()
    start_variables = {}
    preferred_start_cost = 0
    has_preferred_start = False

    # Convert all time inputs into integer minutes
    converted_activities = []

    for activity in activities:

        converted = replace(
            activity,
            duration=duration_to_minutes(activity.duration),
            earliest_start=(
                time_to_minutes(activity.earliest_start)
                if activity.earliest_start is not None else None
            ),
            deadline=(
                time_to_minutes(activity.deadline)
                if activity.deadline is not None else None
            ),
            preferred_start=(
                time_to_minutes(activity.preferred_start)
                if activity.preferred_start is not None else None
            ),
            fixed_start=(
                time_to_minutes(activity.fixed_start)
                if activity.fixed_start is not None else None
            )
        )

        errors = validate_activity(converted)

        if errors:
            raise ValueError(
                f"Invalid activity '{activity.name}': {errors}"
            )

        if activity.name in start_variables:
            raise ValueError(
                f"Duplicate activity name: {activity.name}"
            )

        converted_activities.append(converted)

    # Create one Z3 variable for each activity
    for activity in converted_activities:

        start = Int(f"start_{activity.name}")
        start_variables[activity.name] = start

        # Planning window: 08:00 to 22:00
        solver.add(start >= 480)
        solver.add(start + activity.duration <= 1320)

        # Earliest start constraint
        if activity.earliest_start is not None:
            solver.add(start >= activity.earliest_start)

        # Deadline constraint
        if activity.deadline is not None:
            solver.add(
                start + activity.duration <= activity.deadline
            )

        # Fixed start constraint
        if activity.fixed_start is not None:
            solver.add(start == activity.fixed_start)

        if activity.preferred_start is not None:
            has_preferred_start = True
            deviation = If(
                start >= activity.preferred_start,
                start - activity.preferred_start,
                activity.preferred_start - start
            )
            preferred_start_cost += deviation * activity.priority

    # Maintain the order provided in the activity list
    for i in range(len(converted_activities) - 1):

        current = converted_activities[i]
        next_activity = converted_activities[i + 1]

        solver.add(
            start_variables[current.name] + current.duration
            <= start_variables[next_activity.name]
        )

    if has_preferred_start:
        solver.minimize(preferred_start_cost)

    # Check feasibility
    result = solver.check()

    if result == sat:

        model = solver.model()

        print("Feasible Schedule Generated!")
        print("--------------------------------")

        schedule = []
        for activity in converted_activities:

            start_value = model[
                start_variables[activity.name]
            ].as_long()

            end_value = start_value + activity.duration
            schedule.append({
                "name": activity.name,
                "start": minutes_to_time(start_value),
                "end": minutes_to_time(end_value),
                "start_minutes": start_value,
                "end_minutes": end_value,
            })

            print(f"\nActivity: {activity.name}")
            print(f"Start: {minutes_to_time(start_value)}")
            print(f"End: {minutes_to_time(end_value)}")

        return schedule

    elif result == unsat:

        print("No feasible schedule found.")
        print("Reason: Scheduling constraints are contradictory.")
        return None

    else:

        print("Solver could not determine the result.")
        print("Reason:", solver.reason_unknown())
        return None


if __name__ == "__main__":

    activities = [

        Activity(
            name="Lecture",
            duration="01:30",
            earliest_start="08:00",
            deadline="11:00",
            fixed_start="09:00"
        ),

        Activity(
            name="Gym",
            duration=60,
            earliest_start=630,
            deadline=780
        ),

        Activity(
            name="Study",
            duration="02:00",
            earliest_start="11:00",
            deadline="15:00",
            fixed_start="12:00"
        ),

        Activity(
            name="Reading",
            duration=60,
            earliest_start="13:30",
            deadline=960,
        ),

        Activity(
            name="Writing",
            duration="01:00",
            earliest_start=810,
            deadline="16:00"
        )

    ]

    generate_schedule(activities)
