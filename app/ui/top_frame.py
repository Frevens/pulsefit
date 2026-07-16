import customtkinter


class TopFrame(customtkinter.CTkFrame):
    def __init__(self, parent):
        super().__init__(
            parent,
            fg_color="#2f2f2f",
            corner_radius=0
        )

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=2)
        self.grid_rowconfigure(2, weight=1)

        self.state_label = customtkinter.CTkLabel(
            self,
            text="",
            font=("Montserrat", 20, "bold"),
            text_color="#ff7a00"
        )

        self.state_label.grid(
            row=0,
            column=0,
            sticky="s",
            pady=(20, 0)
        )

        self.timer_label = customtkinter.CTkLabel(
            self,
            text="00:00:00",
            font=("Montserrat ExtraBold", 90),
            text_color="#ffffff"
        )

        self.timer_label.grid(
            row=1,
            column=0,
            sticky="nsew"
        )

        self.sets_label = customtkinter.CTkLabel(
            self,
            text="",
            font=("Montserrat", 16),
            text_color="#cfcfcf"
        )

        self.sets_label.grid(
            row=2,
            column=0,
            sticky="n",
            pady=(0, 20)
        )

    def set_timer(self, text: str) -> None:
        """Updates the clock display with an already-formatted HH:MM:SS string."""

        self.timer_label.configure(text=text)

    def set_state(self, text: str) -> None:
        """Updates the phase label (GET READY / WORKOUT / REST / DONE)."""

        self.state_label.configure(text=text)

    def set_sets_progress(self, text: str) -> None:
        """Updates the 'Set X/N' progress label."""

        self.sets_label.configure(text=text)

    def reset(self) -> None:
        """Resets the whole top frame back to its initial, blank state."""

        self.set_timer("00:00:00")
        self.set_state("")
        self.set_sets_progress("")
