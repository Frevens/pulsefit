import json
from enum import Enum, auto
from pathlib import Path
from typing import Callable, Optional

from app.models.constants import (
    GET_READY_MAX,
    GET_READY_MIN,
    REPETITIONS_MAX,
    REPETITIONS_MIN,
    REST_MAX,
    REST_MIN,
    WORKOUT_MAX,
    WORKOUT_MIN,
)
from app.models.exercise import Exercise
from app.services.timer import Timer


def format_duration(total_seconds: int) -> str:
    """Formats a number of seconds as HH:MM:SS (e.g. 90 -> 00:01:30)."""

    total_seconds = max(0, int(total_seconds))
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def validate_exercise(exercise: Exercise, require_name: bool = True) -> list[str]:
    """Returns the invalid attribute names, or an empty list when valid.

    Start and save share the same rules so an exercise that can be saved can
    always be started (and vice versa).
    """

    invalid = []

    if require_name and not exercise.name.strip():
        invalid.append("name")
    if not GET_READY_MIN <= exercise.get_ready_duration <= GET_READY_MAX:
        invalid.append("get_ready_duration")
    if not WORKOUT_MIN <= exercise.workout_duration <= WORKOUT_MAX:
        invalid.append("workout_duration")
    if not REST_MIN <= exercise.rest_duration <= REST_MAX:
        invalid.append("rest_duration")
    if not REPETITIONS_MIN <= exercise.sets <= REPETITIONS_MAX:
        invalid.append("sets")

    return invalid


def slugify(name: str) -> str:
    """Turns an exercise name into the filename stem used on disk.

    ``"Push Ups"`` becomes ``"push_ups"`` so that the exercise can always be
    written to and read from the same file. Falls back to ``"exercise"`` when
    the name has no usable characters.
    """

    slug = "".join(
        ch if ch.isalnum() or ch in {"-", "_"} else "_" for ch in name.lower()
    ).strip("_")
    return slug or "exercise"


def save_exercise_to_file(exercise: Exercise, folder_path: str | Path | None = None) -> Path:
    data_folder = Path(folder_path) if folder_path is not None else Path(__file__).resolve().parents[1] / "data"
    data_folder.mkdir(parents=True, exist_ok=True)

    target_path = data_folder / f"{slugify(exercise.name)}.json"

    payload = {
        "name": exercise.name,
        "get_ready_duration": exercise.get_ready_duration,
        "workout_duration": exercise.workout_duration,
        "rest_duration": exercise.rest_duration,
        "sets": exercise.sets,
    }

    target_path.write_text(json.dumps(payload, indent=2))
    return target_path


def load_exercise_from_file(name: str, folder_path: str | Path | None = None) -> Exercise:
    data_folder = Path(folder_path) if folder_path is not None else Path(__file__).resolve().parents[1] / "data"
    file_path = data_folder / f"{slugify(name)}.json"
    payload = json.loads(file_path.read_text())

    return Exercise(
        name=payload.get("name", name),
        get_ready_duration=int(payload.get("get_ready_duration", 0) or 0),
        workout_duration=int(payload.get("workout_duration", 0) or 0),
        rest_duration=int(payload.get("rest_duration", 0) or 0),
        sets=int(payload.get("sets", 1) or 1),
    )


class WorkoutState(Enum):
    IDLE = auto()
    GET_READY = auto()
    WORKOUT = auto()
    REST = auto()
    DONE = auto()


class WorkoutEngine:
    """Drives the top-frame clock through an exercise's phases.

    Sequence for N sets:
        GET_READY (countdown)
        -> WORKOUT 1 (count up)
        -> REST (countdown)          <- skipped after the LAST set
        -> WORKOUT 2 (count up)
        -> REST (countdown)
        -> ...
        -> WORKOUT N (count up)
        -> DONE

    ``on_tick(state, seconds, current_set, total_sets)`` is called every
    second (and once immediately on every phase change) with the seconds
    remaining (GET_READY / REST, counting down) or elapsed (WORKOUT,
    counting up) for the *current* phase.
    """

    def __init__(
        self,
        exercise: Exercise,
        on_tick: Optional[Callable[[WorkoutState, int, int, int], None]] = None,
        on_state_change: Optional[Callable[[WorkoutState], None]] = None,
        on_finish: Optional[Callable[[], None]] = None,
    ):
        self.exercise = exercise
        self.on_tick = on_tick
        self.on_state_change = on_state_change
        self.on_finish = on_finish

        self._timer = Timer()
        self.state = WorkoutState.IDLE
        self.current_set = 0
        self._phase_seconds = 0

    @property
    def is_running(self) -> bool:
        return self._timer.running

    @property
    def is_paused(self) -> bool:
        return self._timer.paused

    @property
    def is_finished(self) -> bool:
        return self.state == WorkoutState.DONE

    def get_current_duration(self) -> int:
        return self._phase_seconds

    def start(self, root) -> None:
        """Begins the workout: get-ready countdown for set 1."""

        self.current_set = 1
        self._enter_state(WorkoutState.GET_READY, root)

    def pause(self) -> None:
        self._timer.pause()

    def resume(self) -> None:
        self._timer.resume()

    def cancel(self) -> None:
        """Stops everything and resets back to zero, like a reset."""

        self._timer.cancel()
        self.state = WorkoutState.IDLE
        self.current_set = 0
        self._phase_seconds = 0

        if self.on_tick:
            self.on_tick(self.state, 0, 0, self.exercise.sets)

    def _enter_state(self, state: WorkoutState, root) -> None:
        self.state = state

        if state == WorkoutState.GET_READY:
            self._phase_seconds = self.exercise.get_ready_duration
        elif state == WorkoutState.WORKOUT:
            self._phase_seconds = 0
        elif state == WorkoutState.REST:
            self._phase_seconds = self.exercise.rest_duration
        elif state == WorkoutState.DONE:
            self._timer.cancel()
            self._phase_seconds = 0
            if self.on_state_change:
                self.on_state_change(self.state)
            if self.on_tick:
                self.on_tick(self.state, 0, self.current_set, self.exercise.sets)
            if self.on_finish:
                self.on_finish()
            return

        if self.on_state_change:
            self.on_state_change(self.state)
        if self.on_tick:
            self.on_tick(self.state, self._phase_seconds, self.current_set, self.exercise.sets)

        # A 0-second get-ready/rest should skip straight to the next phase
        # instead of waiting for a full tick.
        if state in (WorkoutState.GET_READY, WorkoutState.REST) and self._phase_seconds <= 0:
            self._advance(root)
            return

        self._timer.start(root, self._on_timer_tick, interval_ms=1000)

    def _on_timer_tick(self, elapsed_seconds: int) -> None:
        root = self._timer._root

        if self.state in (WorkoutState.GET_READY, WorkoutState.REST):
            self._phase_seconds -= 1
            if self.on_tick:
                self.on_tick(self.state, max(self._phase_seconds, 0), self.current_set, self.exercise.sets)
            if self._phase_seconds <= 0:
                self._advance(root)
        elif self.state == WorkoutState.WORKOUT:
            self._phase_seconds = elapsed_seconds
            if self.on_tick:
                self.on_tick(self.state, self._phase_seconds, self.current_set, self.exercise.sets)
            if self._phase_seconds >= self.exercise.workout_duration:
                self._advance(root)

    def _advance(self, root) -> None:
        if self.state == WorkoutState.GET_READY:
            self._enter_state(WorkoutState.WORKOUT, root)
        elif self.state == WorkoutState.WORKOUT:
            if self.current_set >= self.exercise.sets:
                self._enter_state(WorkoutState.DONE, root)
            else:
                self._enter_state(WorkoutState.REST, root)
        elif self.state == WorkoutState.REST:
            self.current_set += 1
            self._enter_state(WorkoutState.WORKOUT, root)
