import pytest

from app.models.exercise import Exercise
from app.services.exercise_engine import validate_exercise


def build_exercise(**overrides) -> Exercise:
    values = {
        "name": "Push Ups",
        "get_ready_duration": 5,
        "workout_duration": 30,
        "rest_duration": 20,
        "sets": 3,
    }
    values.update(overrides)
    return Exercise(**values)


def test_valid_exercise_has_no_errors():
    assert validate_exercise(build_exercise()) == []


@pytest.mark.parametrize(
    "overrides, expected",
    [
        ({"get_ready_duration": 4}, ["get_ready_duration"]),
        ({"get_ready_duration": 21}, ["get_ready_duration"]),
        ({"workout_duration": 0}, ["workout_duration"]),
        ({"workout_duration": 3601}, ["workout_duration"]),
        ({"rest_duration": -1}, ["rest_duration"]),
        ({"rest_duration": 601}, ["rest_duration"]),
        ({"sets": 0}, ["sets"]),
        ({"sets": 1000}, ["sets"]),
    ],
)
def test_validate_exercise_flags_out_of_range_values(overrides, expected):
    assert validate_exercise(build_exercise(**overrides)) == expected


def test_validate_exercise_accepts_boundary_values():
    assert validate_exercise(build_exercise(get_ready_duration=5)) == []
    assert validate_exercise(build_exercise(get_ready_duration=20)) == []
    assert validate_exercise(build_exercise(workout_duration=1)) == []
    assert validate_exercise(build_exercise(workout_duration=3600)) == []
    assert validate_exercise(build_exercise(rest_duration=0)) == []
    assert validate_exercise(build_exercise(rest_duration=600)) == []
    assert validate_exercise(build_exercise(sets=1)) == []
    assert validate_exercise(build_exercise(sets=999)) == []


def test_name_is_required_only_when_requested():
    exercise = build_exercise(name="")

    assert validate_exercise(exercise) == ["name"]
    assert validate_exercise(exercise, require_name=False) == []


def test_multiple_invalid_fields_are_reported_together():
    exercise = build_exercise(
        get_ready_duration=0,
        workout_duration=0,
        rest_duration=601,
        sets=1000,
    )

    assert validate_exercise(exercise) == [
        "get_ready_duration",
        "workout_duration",
        "rest_duration",
        "sets",
    ]
