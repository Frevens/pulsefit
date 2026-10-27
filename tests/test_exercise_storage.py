import json

import pytest

from app.models.exercise import Exercise
from app.services.exercise_engine import (
    format_duration,
    load_exercise_from_file,
    save_exercise_to_file,
    slugify,
)


def build_exercise(name: str = "Push Ups") -> Exercise:
    return Exercise(
        name=name,
        get_ready_duration=5,
        workout_duration=90,
        rest_duration=20,
        sets=3,
    )


def test_slugify_produces_stable_file_stems():
    assert slugify("Push Ups") == "push_ups"
    assert slugify("Push-Ups!!") == "push-ups"
    assert slugify("Push_Ups") == "push_ups"
    assert slugify("  PUSH UPS  ") == "push_ups"
    assert slugify("***") == "exercise"


def test_save_exercise_writes_slugged_json_file(tmp_path):
    exercise = build_exercise()

    target_path = save_exercise_to_file(exercise, folder_path=tmp_path)

    assert target_path == tmp_path / "push_ups.json"
    assert target_path.exists()

    payload = json.loads(target_path.read_text())
    assert payload == {
        "name": "Push Ups",
        "get_ready_duration": 5,
        "workout_duration": 90,
        "rest_duration": 20,
        "sets": 3,
    }


def test_save_then_load_roundtrip_using_the_display_name(tmp_path):
    """Regression: saving "Push Ups" then loading it used to miss the file.

    The selector shows the slug ("push_ups") while the name field shows
    "Push Ups"; both must resolve to the same JSON file.
    """

    exercise = build_exercise()
    saved_path = save_exercise_to_file(exercise, folder_path=tmp_path)

    assert load_exercise_from_file("Push Ups", folder_path=tmp_path) == exercise
    assert load_exercise_from_file("PUSH UPS", folder_path=tmp_path) == exercise
    assert load_exercise_from_file(saved_path.stem, folder_path=tmp_path) == exercise


def test_load_exercise_from_missing_file_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_exercise_from_file("Does Not Exist", folder_path=tmp_path)


def test_format_duration_returns_hhmmss_string():
    assert format_duration(0) == "00:00:00"
    assert format_duration(90) == "00:01:30"
    assert format_duration(3661) == "01:01:01"
