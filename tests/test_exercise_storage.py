import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.models.exercise import Exercise
from app.services.exercise_engine import save_exercise_to_file
from app.services.timer_engine import format_duration


def test_save_exercise_to_file_writes_json(tmp_path):
    exercise = Exercise(
        name="Squats",
        get_ready_duration=3,
        workout_duration=20,
        rest_duration=45,
        sets=3,
    )

    target_path = save_exercise_to_file(exercise, folder_path=tmp_path / "app" / "data")

    assert target_path.exists()

    payload = json.loads(target_path.read_text())
    assert payload["name"] == "Squats"
    assert payload["rest_duration"] == 45
    assert payload["sets"] == 3


def test_format_duration_returns_hhmmss_string():
    assert format_duration(0) == "00:00:00"
    assert format_duration(90) == "00:01:30"
    assert format_duration(3661) == "01:01:01"
