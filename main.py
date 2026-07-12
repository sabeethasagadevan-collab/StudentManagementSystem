"""
main.py
-------
Entry point for the Student Management System.
Run with:  python main.py
"""

import customtkinter as ctk
from config import APPEARANCE_MODE, COLOR_THEME
from login import LoginWindow


def main():
    ctk.set_appearance_mode(APPEARANCE_MODE)
    ctk.set_default_color_theme(COLOR_THEME)

    app = LoginWindow()
    app.mainloop()


if __name__ == "__main__":
    main()
