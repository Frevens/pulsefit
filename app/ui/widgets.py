import customtkinter
from typing import Callable, Union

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
