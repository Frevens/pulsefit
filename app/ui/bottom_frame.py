import json
from pathlib import Path

import customtkinter

from app.models.exercise import Exercise
from app.services.exercise_engine import (
    WorkoutEngine,
    WorkoutState,
    format_duration,
    save_exercise_to_file,
)


class BottomFrame(customtkinter.CTkFrame):
    def __init__(self, parent):
        super().__init__(
            parent,
            fg_color="#3a3a3a",
            corner_radius=0
        )

        self.grid_columnconfigure((0, 1, 2), weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        self.parent_window = parent
        self._field_widgets = {}
        self._engine = None

        self.control_frame = customtkinter.CTkFrame(self, fg_color="transparent")
        self.control_frame.grid(
            row=0,
            column=0,
            columnspan=3,
            padx=20,
            pady=(18, 8),
            sticky="ew"
        )
        self.control_frame.grid_columnconfigure((0, 1), weight=1)

        self.start_button = customtkinter.CTkButton(
            self.control_frame,
            text="Start",
            command=self.start_workout,
            width=300,
            height=44,
            corner_radius=8,
            fg_color="#ff7a00",
            hover_color="#ff5f00",
            text_color="#ffffff",
            font=("Montserrat", 14, "bold")
        )

        self.start_button.grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="ew"
        )

        self.pause_button = customtkinter.CTkButton(
            self.control_frame,
            text="Pause",
            command=self.toggle_pause,
            width=145,
            height=44,
            corner_radius=8,
            fg_color="#00aeff",
            hover_color="#0088cc",
            text_color="#ffffff",
            font=("Montserrat", 14, "bold")
        )

        self.pause_button.grid(
            row=0,
            column=0,
            padx=(0, 6),
            sticky="ew"
        )
        self.pause_button.grid_remove()

        self.cancel_button = customtkinter.CTkButton(
            self.control_frame,
            text="Cancel",
            command=self.cancel_workout,
            width=145,
            height=44,
            corner_radius=8,
            fg_color="#d9534f",
            hover_color="#c9302c",
            text_color="#ffffff",
            font=("Montserrat", 14, "bold")
        )

        self.cancel_button.grid(
            row=0,
            column=1,
            padx=(6, 0),
            sticky="ew"
        )
        self.cancel_button.grid_remove()

        self.name_entry = customtkinter.CTkEntry(
            self,
            placeholder_text="Name",
            width=260,
            height=38,
            justify="center",
            border_width=1,
            fg_color="#4a4a4a",
            text_color="#ffffff"
        )
        self._field_widgets["Name"] = self.name_entry

        self.name_entry.grid(
            row=2,
            column=0,
            columnspan=3,
            padx=20,
            pady=(12, 8),
            sticky="ew"
        )

        self.workout_duration_entry = customtkinter.CTkEntry(
            self,
            placeholder_text="Workout Duration",
            width=260,
            height=38,
            justify="center",
            border_width=1,
            fg_color="#4a4a4a",
            text_color="#ffffff"
        )
        self._field_widgets["Workout Duration"] = self.workout_duration_entry

        self.workout_duration_entry.grid(
            row=4,
            column=0,
            columnspan=3,
            padx=20,
            pady=(0, 8),
            sticky="ew"
        )

        self.get_ready_entry = customtkinter.CTkEntry(
            self,
            placeholder_text="Get Ready",
            width=95,
            height=38,
            justify="center",
            border_width=1,
            fg_color="#4a4a4a",
            text_color="#ffffff"
        )
        self._field_widgets["Get Ready"] = self.get_ready_entry

        self.get_ready_entry.grid(
            row=5,
            column=0,
            padx=(20, 6),
            pady=6
        )

        self.sets_entry = customtkinter.CTkEntry(
            self,
            placeholder_text="Sets",
            width=95,
            height=38,
            justify="center",
            border_width=1,
            fg_color="#4a4a4a",
            text_color="#ffffff"
        )
        self._field_widgets["Sets"] = self.sets_entry

        self.sets_entry.grid(
            row=5,
            column=1,
            padx=6,
            pady=6
        )

        self.rest_duration_entry = customtkinter.CTkEntry(
            self,
            placeholder_text="Rest",
            width=95,
            height=38,
            justify="center",
            border_width=1,
            fg_color="#4a4a4a",
            text_color="#ffffff"
        )
        self._field_widgets["Rest"] = self.rest_duration_entry

        self.rest_duration_entry.grid(
            row=5,
            column=2,
            padx=(6, 20),
            pady=6
        )

        self.save_button = customtkinter.CTkButton(
            self,
            text="Save",
            command=self.save_exercise,
            height=44,
            corner_radius=8,
            fg_color="#00aeff",
            hover_color="#0088cc",
            text_color="#ffffff",
            font=("Montserrat", 14, "bold")
        )

        self.save_button.grid(
            row=8,
            column=0,
            padx=(20, 6),
            pady=(12, 20)
        )

        self.clear_button = customtkinter.CTkButton(
            self,
            text="Clear",
            command=self.clear_form,
            height=44,
            width=145,
            corner_radius=8,
            fg_color="#6c757d",
            hover_color="#5a6268",
            text_color="#ffffff",
            font=("Montserrat", 14, "bold")
        )

        self.clear_button.grid(
            row=8,
            column=1,
            padx=6,
            pady=(12, 20),
            sticky="ew"
        )

        self.sound_checkbox = customtkinter.CTkCheckBox(
            self,
            text="Sound",
            font=("Montserrat", 14),
            text_color="#f5f5f5"
        )

        self.sound_checkbox.grid(
            row=8,
            column=1,
            columnspan=2,
            padx=(150, 0),
            pady=(12, 20),
            sticky="e"
        )

        self.load_button = customtkinter.CTkButton(
            self,
            text="Load",
            command=self.load_exercise,
            height=44,
            corner_radius=8,
            fg_color="#6c757d",
            hover_color="#5a6268",
            text_color="#ffffff",
            font=("Montserrat", 14, "bold")
        )

        self.load_button.grid(
            row=9,
            column=0,
            padx=(20, 6),
            pady=(0, 20)
        )

        self.exercise_selector = customtkinter.CTkComboBox(
            self,
            values=[],
            width=180,
            height=38,
            border_width=1,
            fg_color="#4a4a4a",
            button_color="#6c757d",
            button_hover_color="#5a6268",
            text_color="#ffffff"
        )
        self._field_widgets["Exercise Selection"] = self.exercise_selector

        self.exercise_selector.grid(
            row=9,
            column=1,
            columnspan=2,
            padx=(6, 20),
            pady=(0, 20),
            sticky="ew"
        )

        self.refresh_saved_exercises()

    # ------------------------------------------------------------------
    # Workout controls (top frame driving)
    # ------------------------------------------------------------------

    def start_workout(self):
        name = self.name_entry.get().strip() or "Exercise"

        missing_fields = []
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
            workout_duration = int(self.workout_duration_entry.get().strip())
            get_ready_duration = int(self.get_ready_entry.get().strip())
            rest_duration = int(self.rest_duration_entry.get().strip())
            sets = int(self.sets_entry.get().strip())
        except ValueError:
            self.highlight_missing_fields(["Workout Duration", "Get Ready", "Rest", "Sets"])
            return

        if workout_duration <= 0 or sets <= 0:
            self.highlight_missing_fields(["Workout Duration", "Sets"])
            return

        self.clear_field_highlights()

        exercise = Exercise(
            name=name,
            get_ready_duration=get_ready_duration,
            workout_duration=workout_duration,
            rest_duration=rest_duration,
            sets=sets,
        )

        self._engine = WorkoutEngine(
            exercise,
            on_tick=self._on_engine_tick,
            on_state_change=self._on_engine_state_change,
            on_finish=self._on_engine_finish,
        )

        self.start_button.grid_remove()
        self.pause_button.configure(text="Pause")
        self.pause_button.grid(row=0, column=0, padx=(0, 6), sticky="ew")
        self.cancel_button.grid(row=0, column=1, padx=(6, 0), sticky="ew")

        self._engine.start(self.winfo_toplevel())

    def toggle_pause(self):
        if self._engine is None:
            return

        if self._engine.is_paused:
            self._engine.resume()
            self.pause_button.configure(text="Pause")
        else:
            self._engine.pause()
            self.pause_button.configure(text="Resume")

    def cancel_workout(self):
        if self._engine is not None:
            self._engine.cancel()
            self._engine = None

        self.pause_button.grid_remove()
        self.cancel_button.grid_remove()
        self.start_button.grid(row=0, column=0, columnspan=2, sticky="ew")
        self.pause_button.configure(text="Pause")

        top_frame = getattr(self.parent_window, "top_frame", None)
        if top_frame is not None:
            top_frame.reset()

    def _on_engine_tick(self, state, seconds, current_set, total_sets):
        top_frame = getattr(self.parent_window, "top_frame", None)
        if top_frame is None:
            return

        top_frame.set_timer(format_duration(seconds))
        if state in (WorkoutState.WORKOUT, WorkoutState.REST) and total_sets:
            top_frame.set_sets_progress(f"Set {current_set}/{total_sets}")

    def _on_engine_state_change(self, state):
        top_frame = getattr(self.parent_window, "top_frame", None)
        if top_frame is None:
            return

        labels = {
            WorkoutState.GET_READY: "GET READY",
            WorkoutState.WORKOUT: "WORKOUT",
            WorkoutState.REST: "REST",
            WorkoutState.DONE: "DONE",
        }
        top_frame.set_state(labels.get(state, ""))

    def _on_engine_finish(self):
        self.pause_button.grid_remove()
        self.cancel_button.grid_remove()
        self.start_button.grid(row=0, column=0, columnspan=2, sticky="ew")
        self.pause_button.configure(text="Pause")

    # ------------------------------------------------------------------
    # Form handling (save / load / clear)
    # ------------------------------------------------------------------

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
        self.exercise_selector.set(exercise.name)

        top_frame = getattr(self.parent_window, "top_frame", None)
        if top_frame is not None:
            top_frame.set_timer(format_duration(workout_duration))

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
        else:
            self.exercise_selector.set("")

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

        top_frame = getattr(self.parent_window, "top_frame", None)
        if top_frame is not None:
            workout_duration = int(payload.get("workout_duration", 0) or 0)
            top_frame.set_timer(format_duration(workout_duration))
