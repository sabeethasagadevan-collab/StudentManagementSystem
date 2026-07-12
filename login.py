"""
login.py
--------
Modern split-panel login screen:
  Left  -> branded gradient panel with logo & app name
  Right -> login form (username / password / show-password / login)

On successful auth, destroys itself and launches the Dashboard.
"""

import customtkinter as ctk
from PIL import Image
from config import (APP_NAME, LOGIN_SIZE, COLORS, FONTS, ADMIN_CREDENTIALS,
                     LOGO_PATH)
from utils.helpers import center_window, show_toast


class LoginWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} - Login")
        self.geometry(LOGIN_SIZE)
        self.resizable(False, False)
        center_window(self, 900, 560)
        self.configure(fg_color=COLORS["bg_light"])

        self.grid_columnconfigure(0, weight=4)
        self.grid_columnconfigure(1, weight=6)
        self.grid_rowconfigure(0, weight=1)

        self._build_left_panel()
        self._build_right_panel()

        self.bind("<Return>", lambda e: self._attempt_login())

    # ---------------- LEFT BRAND PANEL ----------------
    def _build_left_panel(self):
        left = ctk.CTkFrame(self, fg_color=COLORS["primary"], corner_radius=0)
        left.grid(row=0, column=0, sticky="nsew")

        wrapper = ctk.CTkFrame(left, fg_color="transparent")
        wrapper.place(relx=0.5, rely=0.5, anchor="center")

        try:
            logo_img = ctk.CTkImage(Image.open(LOGO_PATH), size=(110, 110))
            ctk.CTkLabel(wrapper, image=logo_img, text="").pack(pady=(0, 20))
        except Exception:
            pass

        ctk.CTkLabel(wrapper, text="Student Management", text_color="white",
                     font=("Segoe UI", 24, "bold")).pack()
        ctk.CTkLabel(wrapper, text="System", text_color="white",
                     font=("Segoe UI", 24, "bold")).pack(pady=(0, 15))
        ctk.CTkLabel(wrapper, text="Manage students, records & reports\nall in one modern dashboard.",
                     text_color="#E0E7FF", font=("Segoe UI", 13),
                     justify="center").pack()

    # ---------------- RIGHT LOGIN FORM ----------------
    def _build_right_panel(self):
        right = ctk.CTkFrame(self, fg_color=COLORS["bg_light"], corner_radius=0)
        right.grid(row=0, column=1, sticky="nsew")

        form = ctk.CTkFrame(right, fg_color="white", corner_radius=16,
                             border_width=1, border_color=COLORS["border"])
        form.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.72, relheight=0.72)

        ctk.CTkLabel(form, text="Welcome Back 👋", font=FONTS["title"],
                     text_color=COLORS["text_dark"]).pack(pady=(40, 5))
        ctk.CTkLabel(form, text="Sign in to continue to your dashboard",
                     font=FONTS["body"], text_color=COLORS["text_muted"]).pack(pady=(0, 25))

        ctk.CTkLabel(form, text="Username", font=FONTS["small"],
                     text_color=COLORS["text_muted"]).pack(anchor="w", padx=50)
        self.username_entry = ctk.CTkEntry(form, placeholder_text="admin",
                                            height=42, corner_radius=8, width=320)
        self.username_entry.pack(pady=(4, 16), padx=50)

        ctk.CTkLabel(form, text="Password", font=FONTS["small"],
                     text_color=COLORS["text_muted"]).pack(anchor="w", padx=50)

        pw_frame = ctk.CTkFrame(form, fg_color="transparent")
        pw_frame.pack(pady=(4, 6), padx=50, fill="x")

        self.password_entry = ctk.CTkEntry(pw_frame, placeholder_text="••••••••",
                                            show="*", height=42, corner_radius=8, width=270)
        self.password_entry.pack(side="left")

        self.show_pw = ctk.CTkCheckBox(pw_frame, text="", width=20,
                                        command=self._toggle_password)
        self.show_pw.pack(side="left", padx=(8, 0))

        self.error_label = ctk.CTkLabel(form, text="", text_color=COLORS["danger"],
                                         font=FONTS["small"])
        self.error_label.pack(pady=(4, 0))

        ctk.CTkButton(form, text="Login", height=44, corner_radius=8,
                      fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
                      font=FONTS["button"], command=self._attempt_login,
                      width=320).pack(pady=(18, 8), padx=50)

        ctk.CTkLabel(form, text="Default: admin / admin123",
                     font=FONTS["small"], text_color=COLORS["text_muted"]).pack(pady=(10, 0))

    def _toggle_password(self):
        self.password_entry.configure(show="" if self.show_pw.get() else "*")

    def _attempt_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            self.error_label.configure(text="Please enter both username and password.")
            return

        if ADMIN_CREDENTIALS.get(username) == password:
            self.error_label.configure(text="")
            self.destroy()
            from dashboard import Dashboard
            app = Dashboard()
            app.mainloop()
        else:
            self.error_label.configure(text="Invalid username or password.")
            show_toast(self, "Login failed. Check your credentials.", kind="error")


if __name__ == "__main__":
    ctk.set_appearance_mode("Light")
    ctk.set_default_color_theme("blue")
    LoginWindow().mainloop()
