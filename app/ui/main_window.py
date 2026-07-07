import customtkinter
from typing import Callable, Union

from app.services import timer as timer_service


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("PulseFit")
        self.geometry("400x720")
        self.configure(fg_color="#2f2f2f")

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # ------------------------
        # TOP SECTION
        # ------------------------

        self.top_frame = customtkinter.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.top_frame.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.top_frame.grid_columnconfigure(0, weight=1)
        self.top_frame.grid_rowconfigure(0, weight=1)

        self.timer_label = customtkinter.CTkLabel(
            self.top_frame,
            text="0 s",
            font=("Arial", 82, "bold"),
            text_color="#ffffff"
        )

        self.timer_label.grid(
            row=0,
            column=0,
            padx=20,
            pady=20
        )


        self.duration_label = customtkinter.CTkLabel(
            self.top_frame,
            text="Workout Duration",
            text_color="#f5f5f5",
            font=("Arial", 14, "bold")
        )

        self.duration_label.grid(
            row=1,
            column=0,
            pady=(10, 0)
        )


        self.spinbox = FloatSpinbox(
            self.top_frame,
            width=100,
            step_size=1
        )

        self.spinbox.grid(
            row=2,
            column=0,
            pady=10
        )


        self.button = customtkinter.CTkButton(
            self.top_frame,
            text="Start",
            command=self.button_callback,
            fg_color="#00aeff",
            hover_color="#00aeff",
            text_color="#ffffff",
            font=("Arial", 14, "bold")
        )

        self.button.grid(
            row=3,
            column=0,
            padx=20,
            pady=20,
            sticky="ew"
        )


        # ------------------------
        # OPTIONS SECTION
        # ------------------------

        self.options_frame = customtkinter.CTkFrame(
            self,
            fg_color="#3a3a3a"
        )

        self.options_frame.grid(
            row=1,
            column=0,
            padx=20,
            pady=20,
            sticky="nsew"
        )


        self.checkbox_1 = customtkinter.CTkCheckBox(
            self.options_frame,
            text="Preparation",
            command=self.toggle_preparation,
            text_color="#f5f5f5"
        )

        self.checkbox_1.grid(
            row=0,
            column=0,
            padx=10,
            pady=10,
            sticky="w"
        )


        self.prep_spinbox = FloatSpinbox(
            self.options_frame,
            width=100,
            step_size=1
        )

        self.prep_spinbox.set(5)

        self.prep_spinbox.grid(
            row=1,
            column=0,
            padx=30,
            pady=(0, 10),
            sticky="w"
        )

        self.prep_spinbox.grid_remove()


        self.checkbox_2 = customtkinter.CTkCheckBox(
            self.options_frame,
            text="Sound on finish",
            text_color="#f5f5f5"
        )

        self.checkbox_2.grid(
            row=2,
            column=0,
            padx=10,
            pady=10,
            sticky="w"
        )


        self.target_seconds = 0


    def toggle_preparation(self):
        if self.checkbox_1.get():
            self.prep_spinbox.grid()
        else:
            self.prep_spinbox.grid_remove()


    def button_callback(self):
        if timer_service.is_timer_running(self):
            self.reset_timer_state()
            return

        seconds = self.spinbox.get()

        self.target_seconds = timer_service.normalize_seconds(seconds)
        preparation_seconds = 0

        if self.checkbox_1.get():
            preparation_value = self.prep_spinbox.get()
            if preparation_value is not None:
                preparation_seconds = timer_service.normalize_seconds(preparation_value)

        self.button.configure(
            text="Cancel",
            state="normal"
        )

        self.timer_label.configure(
            text="0 s"
        )

        timer_service.start_timer(
            self.target_seconds,
            self.update_timer_label,
            self,
            preparation_seconds=preparation_seconds
        )


    def reset_timer_state(self):
        timer_service.cancel_timer(self)
        self.button.configure(text="Start", state="normal")
        self.timer_label.configure(text="0 s")


    def update_timer_label(self, value: int):
        self.timer_label.configure(
            text=f"{value} s"
        )

        if value >= self.target_seconds:
            self.button.configure(
                text="Start",
                state="normal"
            )



class FloatSpinbox(customtkinter.CTkFrame):

    def __init__(
        self,
        *args,
        width: int = 100,
        height: int = 32,
        step_size: Union[int, float] = 1,
        command: Callable = None,
        **kwargs
    ):
        super().__init__(
            *args,
            width=width,
            height=height,
            **kwargs
        )

        self.step_size = step_size
        self.command = command

        self.configure(
            fg_color="#3a3a3a"
        )

        self.grid_columnconfigure((0, 2), weight=0)
        self.grid_columnconfigure(1, weight=1)


        self.subtract_button = customtkinter.CTkButton(
            self,
            text="-",
            width=26,
            command=self.subtract_button_callback,
            fg_color="#00aeff",
            hover_color="#00aeff"
        )

        self.subtract_button.grid(
            row=0,
            column=0,
            padx=(3,0),
            pady=3
        )


        self.entry = customtkinter.CTkEntry(
            self,
            width=50,
            border_width=0,
            fg_color="#4a4a4a",
            text_color="#ffffff"
        )

        self.entry.grid(
            row=0,
            column=1,
            padx=3,
            pady=3,
            sticky="ew"
        )


        self.add_button = customtkinter.CTkButton(
            self,
            text="+",
            width=26,
            command=self.add_button_callback,
            fg_color="#00aeff",
            hover_color="#00aeff"
        )

        self.add_button.grid(
            row=0,
            column=2,
            padx=(0,3),
            pady=3
        )


        self.entry.insert(
            0,
            "0"
        )


    def add_button_callback(self):
        try:
            value = float(self.entry.get()) + self.step_size
            self.set(value)

        except ValueError:
            return


    def subtract_button_callback(self):
        try:
            value = float(self.entry.get()) - self.step_size
            self.set(value)

        except ValueError:
            return


    def get(self):
        try:
            return float(self.entry.get())

        except ValueError:
            return None


    def set(self, value):
        self.entry.delete(0, "end")
        self.entry.insert(0, str(int(value)))



app = App()


def main():
    app.mainloop()


if __name__ == "__main__":
    main()