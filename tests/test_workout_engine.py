import sys
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.models.exercise import Exercise
from app.models.routine import Routine
from app.models.routine_step import RoutineStep
from app.models.workout_state import WorkoutState
from app.services.workout_engine import WorkoutEngine
from app.ui.bottom_frame import BottomFrame


def build_engine():
    exercise = Exercise(
        name="Push Ups",
        get_ready_duration=3,
        workout_duration=18,
        rest_duration=5,
        sets=2,
    )
    routine = Routine(name="Sample Routine", steps=[RoutineStep(exercise=exercise, transition_duration=1)])
    return WorkoutEngine(routine)


def test_engine_starts_idle_until_started():
    engine = build_engine()

    assert engine.current_state == WorkoutState.GET_READY
    assert engine.is_running is False
    assert engine.is_paused is False
    assert engine.is_finished is False
    assert engine.get_current_duration() == 3


def test_engine_advances_from_get_ready_to_workout_after_ticks():
    engine = build_engine()
    engine.start()

    for _ in range(3):
        engine.tick()

    assert engine.current_state == WorkoutState.WORKOUT
    assert engine.elapsed_seconds == 0
    assert engine.get_current_duration() == 18


def test_pause_button_cancels_timer_and_updates_state():
    frame = BottomFrame.__new__(BottomFrame)

    class DummyButton:
        def __init__(self, text):
            self.text = text

        def cget(self, name):
            if name == "text":
                return self.text
            return None

        def configure(self, **kwargs):
            if "text" in kwargs:
                self.text = kwargs["text"]

    frame.pause_button = DummyButton("Pause")
    frame.cancel_button = DummyButton("")
    frame.start_button = DummyButton("")
    frame.parent_window = type("Parent", (), {})()
    frame.winfo_toplevel = lambda: object()
    frame._engine = None

    with patch("app.ui.bottom_frame.cancel_timer") as cancel_timer_mock:
        frame.toggle_pause()

    assert frame.pause_button.text == "Resume"
    cancel_timer_mock.assert_called_once()
