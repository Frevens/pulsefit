from app.models.exercise import Exercise
from app.services.exercise_engine import WorkoutEngine, WorkoutState


def build_exercise(**overrides) -> Exercise:
    values = {
        "name": "Push Ups",
        "get_ready_duration": 2,
        "workout_duration": 5,
        "rest_duration": 2,
        "sets": 2,
    }
    values.update(overrides)
    return Exercise(**values)


def test_workout_takes_exactly_the_expected_number_of_seconds(fake_root):
    """2s get-ready + 5s workout + 2s rest + 5s workout = 14s.

    Regression test: duplicating timer chains made this finish in ~9 seconds.
    """

    engine = WorkoutEngine(build_exercise())
    engine.start(fake_root)

    expected_seconds = 2 + 5 + 2 + 5

    for _ in range(expected_seconds - 1):
        fake_root.run_second()
        assert engine.is_finished is False
        assert fake_root.pending == 1

    fake_root.run_second()

    assert engine.is_finished is True
    assert fake_root.pending == 0


def test_state_sequence_runs_get_ready_workout_rest_workout_done(fake_root):
    transitions = []
    engine = WorkoutEngine(
        build_exercise(),
        on_state_change=lambda state: transitions.append(
            (state.name, engine.current_set)
        ),
    )

    engine.start(fake_root)

    for _ in range(2 + 5 + 2 + 5):
        fake_root.run_second()
        if engine.is_finished:
            break

    assert transitions == [
        ("GET_READY", 1),
        ("WORKOUT", 1),
        ("REST", 1),
        ("WORKOUT", 2),
        ("DONE", 2),
    ]


def test_zero_get_ready_and_rest_are_skipped_without_extra_ticks(fake_root):
    engine = WorkoutEngine(
        build_exercise(get_ready_duration=0, workout_duration=3, rest_duration=0)
    )

    engine.start(fake_root)
    assert engine.state == WorkoutState.WORKOUT
    assert engine.current_set == 1

    for _ in range(3 + 3 - 1):
        fake_root.run_second()
        assert engine.is_finished is False
        assert fake_root.pending == 1

    fake_root.run_second()

    assert engine.is_finished is True
    assert engine.current_set == 2
    assert fake_root.pending == 0


def test_pause_freezes_the_workout_clock_until_resumed(fake_root):
    engine = WorkoutEngine(
        build_exercise(
            get_ready_duration=0,
            workout_duration=3,
            rest_duration=0,
            sets=1,
        )
    )

    engine.start(fake_root)
    fake_root.run_second()

    assert engine.state == WorkoutState.WORKOUT
    assert engine.get_current_duration() == 1

    engine.pause()
    for _ in range(3):
        fake_root.run_second()

    assert engine.is_paused is True
    assert engine.get_current_duration() == 1

    engine.resume()
    fake_root.run_second()
    fake_root.run_second()

    assert engine.is_finished is True


def test_cancel_resets_engine_and_stops_the_timer(fake_root):
    ticks = []
    engine = WorkoutEngine(build_exercise(get_ready_duration=3), on_tick=lambda *args: ticks.append(args))

    engine.start(fake_root)
    fake_root.run_second()

    engine.cancel()

    assert engine.state == WorkoutState.IDLE
    assert engine.current_set == 0
    assert engine.is_running is False
    assert fake_root.pending == 0
    assert ticks[-1][0] == WorkoutState.IDLE

    fake_root.run_second()
    assert engine.state == WorkoutState.IDLE


def test_on_finish_is_called_once_when_the_workout_ends(fake_root):
    finished_calls = []
    engine = WorkoutEngine(
        build_exercise(get_ready_duration=0, workout_duration=1, rest_duration=0, sets=1),
        on_finish=lambda: finished_calls.append(True),
    )

    engine.start(fake_root)
    fake_root.run_second()
    fake_root.run_second()

    assert engine.is_finished is True
    assert finished_calls == [True]
