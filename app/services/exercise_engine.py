import json
from pathlib import Path

from app.models.exercise import Exercise
from app.ui.bottom_frame import BottomFrame
from app.ui.top_frame import TopFrame
from app.services.timer import Timer


def save_exercise_to_file(exercise: Exercise, folder_path: str | Path | None = None) -> Path:
    data_folder = Path(folder_path) if folder_path is not None else Path(__file__).resolve().parents[1] / "data"
    data_folder.mkdir(parents=True, exist_ok=True)

    slug = "".join(ch if ch.isalnum() or ch in {"-", "_"} else "_" for ch in exercise.name.lower()).strip("_") or "exercise"
    target_path = data_folder / f"{slug}.json"

    payload = {
        "name": exercise.name,
        "get_ready_duration": exercise.get_ready_duration,
        "workout_duration": exercise.workout_duration,
        "rest_duration": exercise.rest_duration,
        "sets": exercise.sets,
    }

    target_path.write_text(json.dumps(payload, indent=2))
    return target_path
#######   TOP FRAME   ##############

def set_timer(self, value):
        self._timer_value = normalize_seconds(value)
        self.timer_label.configure(text=str(value))

def get_timer_value(self):
    return self._timer_value

def start_countdown(self, total_seconds, root):
    if total_seconds is None:
        self.set_timer("00:00:00")
        return

    start_value = normalize_seconds(total_seconds)
    self._timer_value = start_value
    self.set_timer(format_duration(start_value))

    start_countdown(
        start_value,
        lambda value: self.set_timer(format_duration(value)),
        root,
        interval_ms=1000,
    )

##########  BOTTOM FRAME  #################
def start_workout(self):

    exercise = Exercise(
        ...
    )

    self.engine.load(exercise)
    self.engine.start()

def toggle_pause(self):

    if self.engine.is_paused:
        self.engine.resume()
    else:
        self.engine.pause()

    self.update_buttons()

def cancel_workout(self):
    self.pause_button.grid_remove()
    self.cancel_button.grid_remove()
    self.start_button.grid(row=0, column=0, columnspan=2, sticky="ew")
    self.pause_button.configure(text="Pause")
    self._paused_timer_value = 0
    cancel_timer(self.winfo_toplevel())
    if hasattr(self.parent_window, "top_frame"):
        self.parent_window.top_frame.set_timer("00:00:00")

def save_exercise(self):
    name = self.name_entry.get().strip()
    missing_fields = []
    if not name:
        missing_fields.append("Name")
    if not self.workout_duration_entry.get().strip():
        missing_fields.append("Workout Duration")
    if not self.get_ready_entry.get().strip():
        missing_fields.append("Get Ready")
    if not self.rest_duration_entry.get().strip():
        missing_fields.append("Rest")
    if not self.sets_entry.get().strip():
        missing_fields.append("Sets")

    if missing_fields:
        self.highlight_missing_fields(missing_fields)
        return

    try:
        workout_duration = int(self.workout_duration_entry.get().strip() or 0)
        get_ready_duration = int(self.get_ready_entry.get().strip() or 0)
        rest_duration = int(self.rest_duration_entry.get().strip() or 0)
        sets = int(self.sets_entry.get().strip() or 0)
    except ValueError:
        self.highlight_missing_fields(["Workout Duration", "Get Ready", "Rest", "Sets"])
        return

    exercise = Exercise(
        name=name,
        get_ready_duration=get_ready_duration,
        workout_duration=workout_duration,
        rest_duration=rest_duration,
        sets=sets,
    )

    save_exercise_to_file(exercise)
    self.clear_field_highlights()
    self.refresh_saved_exercises()
    if hasattr(self.parent_window, "top_frame"):
        self.parent_window.top_frame.set_timer(format_duration(workout_duration))

def clear_form(self):
    self.name_entry.delete(0, "end")
    self.workout_duration_entry.delete(0, "end")
    self.get_ready_entry.delete(0, "end")
    self.rest_duration_entry.delete(0, "end")
    self.sets_entry.delete(0, "end")
    self.clear_field_highlights()

def highlight_missing_fields(self, missing_fields):
    for field_name, widget in self._field_widgets.items():
        if field_name in missing_fields:
            widget.configure(border_width=2, border_color="#ff6b6b")
        else:
            widget.configure(border_width=1, border_color="#4a4a4a")

def clear_field_highlights(self):
    for widget in self._field_widgets.values():
        widget.configure(border_width=1, border_color="#4a4a4a")

def refresh_saved_exercises(self):
    data_dir = Path(__file__).resolve().parents[1] / "data"
    if not data_dir.exists():
        self.exercise_selector.configure(values=[])
        return

    saved_files = sorted(data_dir.glob("*.json"))
    options = [path.stem for path in saved_files]
    self.exercise_selector.configure(values=options)

    if options:
        self.exercise_selector.set(options[0])

def load_exercise(self):
    selected_name = self.exercise_selector.get().strip()
    if not selected_name:
        self.highlight_missing_fields(["Exercise Selection"])
        return

    data_dir = Path(__file__).resolve().parents[1] / "data"
    file_path = data_dir / f"{selected_name}.json"

    if not file_path.exists():
        self.highlight_missing_fields(["Exercise Selection"])
        return

    try:
        payload = json.loads(file_path.read_text())
    except (json.JSONDecodeError, OSError):
        self.highlight_missing_fields(["Exercise Selection"])
        return

    self.name_entry.delete(0, "end")
    self.name_entry.insert(0, payload.get("name", ""))

    self.workout_duration_entry.delete(0, "end")
    self.workout_duration_entry.insert(0, str(payload.get("workout_duration", "")))

    self.get_ready_entry.delete(0, "end")
    self.get_ready_entry.insert(0, str(payload.get("get_ready_duration", "")))

    self.rest_duration_entry.delete(0, "end")
    self.rest_duration_entry.insert(0, str(payload.get("rest_duration", "")))

    self.sets_entry.delete(0, "end")
    self.sets_entry.insert(0, str(payload.get("sets", "")))
    self.clear_field_highlights()

    if hasattr(self.parent_window, "top_frame"):
        workout_duration = int(payload.get("workout_duration", 0) or 0)
        self.parent_window.top_frame.set_timer(format_duration(workout_duration))