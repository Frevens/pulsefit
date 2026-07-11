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

        self._timer_value = 0

        self.timer_label = customtkinter.CTkLabel(
            self,
            text="00:00:00",
            font=("Montserrat ExtraBold", 90),
            text_color="#ffffff"
        )

        self.timer_label.grid(
            row=0,
            column=0,
            sticky="nsew"
        )