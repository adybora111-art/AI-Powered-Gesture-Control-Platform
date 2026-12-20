import customtkinter as ctk

from gui import GestureControlGUI

if __name__ == "__main__":

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    try:
        app = GestureControlGUI()
        app.mainloop()

    except Exception as e:
        print("Application startup error:", e)
        raise
