import customtkinter

from app.ui.widgets import FloatSpinbox


class BottomFrame(customtkinter.CTkFrame):
    def __init__(self, parent):
        super().__init__(
            parent,
            fg_color="#3a3a3a",
            corner_radius=0
        )

        self.grid_columnconfigure(0, weight=1)


        self.duration_label = customtkinter.CTkLabel(
            self,
            text="Workout Duration",
            font=("Montserrat Bold", 20),
            text_color="#f5f5f5"
        )

        self.duration_label.grid(
            row=0,
            column=0,
            padx=20,
            pady=(20, 5)
        )


        self.spinbox = FloatSpinbox(
            self,
            width=100,
            step_size=1
        )

        self.spinbox.grid(
            row=1,
            column=0,
            padx=20,
            pady=(0, 10)
        )


        self.start_button = customtkinter.CTkButton(
            self,
            text="Start",
            fg_color="#ff7a00",
            hover_color="#ff5f00",
            text_color="#ffffff",
            font=("Montserrat", 14, "bold")
        )

        self.start_button.grid(
            row=2,
            column=0,
            padx=20,
            pady=10,
            sticky="ew"
        )


        self.options_frame = customtkinter.CTkFrame(
            self,
            fg_color="#2f2f2f"
        )

        self.options_frame.grid(
            row=3,
            column=0,
            padx=20,
            pady=(10,20),
            sticky="ew"
        )


        self.options_frame.grid_columnconfigure(
            (0,1),
            weight=1
        )


        self.preparation_checkbox = customtkinter.CTkCheckBox(
            self.options_frame,
            text="Get Ready",
            font=("Montserrat", 14),
            text_color="#f5f5f5"
        )

        self.preparation_checkbox.grid(
            row=0,
            column=0,
            padx=10,
            pady=10
        )


        self.sound_checkbox = customtkinter.CTkCheckBox(
            self.options_frame,
            text="Sound",
            font=("Montserrat", 14),
            text_color="#f5f5f5"
        )

        self.sound_checkbox.grid(
            row=0,
            column=1,
            padx=10,
            pady=10
        )