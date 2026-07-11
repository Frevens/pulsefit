import json
from pathlib import Path

import customtkinter

from app.models.exercise import Exercise
from app.services.exercise_engine import save_exercise_to_file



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
        self._paused_timer_value = 0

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