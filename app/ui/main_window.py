import customtkinter

from app.ui.top_frame import TopFrame
from app.ui.bottom_frame import BottomFrame

customtkinter.set_appearance_mode("dark")
customtkinter.deactivate_automatic_dpi_awareness()
customtkinter.set_widget_scaling(1.0)  # widget dimensions and text size
customtkinter.set_window_scaling(1.0)  # window geometry dimensions

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("PulseFit")
        self.geometry("400x600")
        self.configure(fg_color="#2f2f2f")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.top_frame = TopFrame(self)
        self.top_frame.grid(
            row=0,
            column=0,
            padx=0,
            pady=0,
            sticky="nsew"
        )

        self.bottom_frame = BottomFrame(self)
        self.bottom_frame.grid(
            row=1,
            column=0,
            padx=0,
            pady=0,
            sticky="nsew"
        )


def main() -> None:
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()