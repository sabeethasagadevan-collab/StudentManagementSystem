"""
utils/helpers.py
-----------------
Small reusable UI/logic helpers shared across modules:
- window centering
- toast-style popup messages
- ID / date utilities
"""

import datetime
import uuid
import tkinter as tk
from tkinter import ttk
import customtkinter as ctk


def style_treeview():
    """
    Applies a clean, modern flat style to ttk.Treeview widgets so they
    visually match the CustomTkinter theme used everywhere else.
    Safe to call multiple times (idempotent).
    """
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview",
                     background="white",
                     foreground="#111827",
                     fieldbackground="white",
                     rowheight=32,
                     borderwidth=0,
                     font=("Segoe UI", 11))
    style.configure("Treeview.Heading",
                     background="#F3F4F6",
                     foreground="#374151",
                     font=("Segoe UI", 11, "bold"),
                     relief="flat")
    style.map("Treeview",
               background=[("selected", "#4F46E5")],
               foreground=[("selected", "white")])
    style.map("Treeview.Heading", background=[("active", "#E5E7EB")])


def center_window(window, width: int, height: int):
    """Centers any Tk / CTk window on the user's screen."""
    window.update_idletasks()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = int((screen_width / 2) - (width / 2))
    y = int((screen_height / 2) - (height / 2))
    window.geometry(f"{width}x{height}+{x}+{y}")


def generate_student_id():
    """Generates a short unique ID, e.g. STU-8F3A21."""
    return "STU-" + uuid.uuid4().hex[:6].upper()


def current_date():
    return datetime.date.today().strftime("%Y-%m-%d")


def show_toast(parent, message: str, kind: str = "info", duration_ms: int = 2200):
    """
    Lightweight, non-blocking notification banner that fades in at the
    top of a window instead of an intrusive OS message box.
    kind: "info" | "success" | "error" | "warning"
    """
    colors = {
        "info": "#2563EB",
        "success": "#16A34A",
        "error": "#DC2626",
        "warning": "#D97706",
    }
    bg = colors.get(kind, "#2563EB")

    toast = ctk.CTkFrame(parent, fg_color=bg, corner_radius=10)
    label = ctk.CTkLabel(toast, text=message, text_color="white",
                          font=("Segoe UI", 13, "bold"), padx=18, pady=10)
    label.pack()
    toast.place(relx=0.5, rely=0.06, anchor="n")
    toast.lift()
    parent.after(duration_ms, toast.destroy)


def confirm_dialog(parent, title: str, message: str) -> bool:
    """Simple confirm (Yes/No) dialog built with CTk widgets for style
    consistency, returns True/False."""
    result = {"value": False}
    dialog = ctk.CTkToplevel(parent)
    dialog.title(title)
    dialog.geometry("380x180")
    dialog.grab_set()
    dialog.resizable(False, False)
    center_window(dialog, 380, 180)

    ctk.CTkLabel(dialog, text=message, font=("Segoe UI", 14),
                 wraplength=320, justify="center").pack(pady=(30, 20), padx=20)

    btn_frame = ctk.CTkFrame(dialog, fg_color="transparent")
    btn_frame.pack(pady=10)

    def on_yes():
        result["value"] = True
        dialog.destroy()

    def on_no():
        result["value"] = False
        dialog.destroy()

    ctk.CTkButton(btn_frame, text="Yes, Delete", fg_color="#DC2626",
                  hover_color="#B91C1C", width=120, command=on_yes).pack(side="left", padx=10)
    ctk.CTkButton(btn_frame, text="Cancel", fg_color="#6B7280",
                  hover_color="#4B5563", width=120, command=on_no).pack(side="left", padx=10)

    dialog.wait_window()
    return result["value"]
