"""
dashboard.py
------------
The main application shell shown after a successful login.

Layout:
  ┌───────────────┬─────────────────────────────────────────┐
  │   Sidebar      │   Top bar (page title + user info)       │
  │  (navigation)  ├─────────────────────────────────────────┤
  │                │   Content area (swaps per module)        │
  └───────────────┴─────────────────────────────────────────┘

Each nav button swaps the visible frame inside `self.content` without
opening new windows, which keeps the experience fast and app-like.
"""

import customtkinter as ctk
from PIL import Image
from config import APP_NAME, DASHBOARD_SIZE, COLORS, FONTS, ICONS_DIR, LOGO_PATH
from utils.helpers import center_window
from database import Database

import os


class Dashboard(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.db = Database()

        self.title(f"{APP_NAME} - Dashboard")
        self.geometry(DASHBOARD_SIZE)
        self.minsize(1080, 640)
        center_window(self, 1200, 720)
        self.configure(fg_color=COLORS["bg_light"])

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.current_frame = None
        self.nav_buttons = {}

        self._build_sidebar()
        self._build_main_area()
        self.show_home()

    # ------------------------------------------------------------------
    # SIDEBAR
    # ------------------------------------------------------------------
    def _icon(self, name, size=(20, 20)):
        path = os.path.join(ICONS_DIR, f"{name}.png")
        try:
            return ctk.CTkImage(Image.open(path), size=size)
        except Exception:
            return None

    def _build_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=COLORS["bg_dark"])
        sidebar.grid(row=0, column=0, sticky="nsw")
        sidebar.grid_propagate(False)

        logo_row = ctk.CTkFrame(sidebar, fg_color="transparent")
        logo_row.pack(pady=(24, 30), padx=20, fill="x")
        try:
            logo_img = ctk.CTkImage(Image.open(LOGO_PATH), size=(36, 36))
            ctk.CTkLabel(logo_row, image=logo_img, text="").pack(side="left")
        except Exception:
            pass
        ctk.CTkLabel(logo_row, text="  SMS", font=("Segoe UI", 18, "bold"),
                     text_color="white").pack(side="left")

        nav_items = [
            ("home", "dashboard", "Dashboard"),
            ("add", "add", "Add Student"),
            ("update", "edit", "Update Student"),
            ("search", "search", "Search Student"),
            ("delete", "delete", "Delete Student"),
            ("reports", "report", "Reports"),
            ("charts", "chart", "Charts & Analytics"),
        ]

        for key, icon_name, label in nav_items:
            btn = ctk.CTkButton(
                sidebar, text=f"  {label}", image=self._icon(icon_name),
                anchor="w", height=42, corner_radius=8,
                fg_color="transparent", hover_color="#1F2937",
                text_color="#D1D5DB", font=FONTS["body"],
                command=lambda k=key: self._navigate(k),
            )
            btn.pack(padx=16, pady=4, fill="x")
            self.nav_buttons[key] = btn

        # Spacer
        ctk.CTkFrame(sidebar, fg_color="transparent").pack(expand=True, fill="both")

        ctk.CTkButton(
            sidebar, text="  Logout", image=self._icon("logout"),
            anchor="w", height=42, corner_radius=8,
            fg_color="transparent", hover_color=COLORS["danger"],
            text_color="#F87171", font=FONTS["body"],
            command=self._logout,
        ).pack(padx=16, pady=(4, 24), fill="x")

    def _navigate(self, key):
        for k, btn in self.nav_buttons.items():
            btn.configure(fg_color=COLORS["primary"] if k == key else "transparent")

        routes = {
            "home": self.show_home,
            "add": self.show_add,
            "update": self.show_update,
            "search": self.show_search,
            "delete": self.show_delete,
            "reports": self.show_reports,
            "charts": self.show_charts,
        }
        self.page_title.configure(text=dict(
            home="Dashboard Overview", add="Add New Student", update="Update Student",
            search="Search Students", delete="Delete Student", reports="Reports",
            charts="Charts & Analytics")[key])
        routes[key]()

    def _logout(self):
        self.destroy()
        from login import LoginWindow
        ctk.set_appearance_mode("Light")
        LoginWindow().mainloop()

    # ------------------------------------------------------------------
    # MAIN AREA (topbar + content)
    # ------------------------------------------------------------------
    def _build_main_area(self):
        main = ctk.CTkFrame(self, fg_color=COLORS["bg_light"], corner_radius=0)
        main.grid(row=0, column=1, sticky="nsew")
        main.grid_rowconfigure(1, weight=1)
        main.grid_columnconfigure(0, weight=1)

        topbar = ctk.CTkFrame(main, height=64, fg_color="white",
                               border_width=0, corner_radius=0)
        topbar.grid(row=0, column=0, sticky="ew")
        topbar.grid_propagate(False)

        self.page_title = ctk.CTkLabel(topbar, text="Dashboard Overview",
                                        font=FONTS["heading"], text_color=COLORS["text_dark"])
        self.page_title.pack(side="left", padx=24)

        ctk.CTkLabel(topbar, text="👤 Admin", font=FONTS["body"],
                     text_color=COLORS["text_muted"]).pack(side="right", padx=24)

        self.content = ctk.CTkFrame(main, fg_color=COLORS["bg_light"], corner_radius=0)
        self.content.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

    def _set_content(self, frame_cls, *args, **kwargs):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = frame_cls(self.content, self.db, *args, **kwargs)
        self.current_frame.grid(row=0, column=0, sticky="nsew")

    # ------------------------------------------------------------------
    # PAGES
    # ------------------------------------------------------------------
    def show_home(self):
        self.nav_buttons["home"].configure(fg_color=COLORS["primary"])
        for k, b in self.nav_buttons.items():
            if k != "home":
                b.configure(fg_color="transparent")
        self._set_content(_HomeFrame, navigate_callback=self._navigate)

    def show_add(self):
        from add_student import AddStudentFrame
        self._set_content(AddStudentFrame)

    def show_update(self):
        from update_student import UpdateStudentFrame
        self._set_content(UpdateStudentFrame)

    def show_search(self):
        from search_student import SearchStudentFrame
        self._set_content(SearchStudentFrame)

    def show_delete(self):
        from delete_student import DeleteStudentFrame
        self._set_content(DeleteStudentFrame)

    def show_reports(self):
        from reports import ReportsFrame
        self._set_content(ReportsFrame)

    def show_charts(self):
        from charts import ChartsFrame
        self._set_content(ChartsFrame)


class _HomeFrame(ctk.CTkFrame):
    """Overview page: quick stats + shortcuts, shown right after login."""

    def __init__(self, parent, db, navigate_callback=None):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.navigate_callback = navigate_callback
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self._build()

    def _stat_card(self, row, col, title, value, color, icon_text):
        card = ctk.CTkFrame(self, fg_color="white", corner_radius=14,
                             border_width=1, border_color=COLORS["border"])
        card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")

        top = ctk.CTkFrame(card, fg_color="transparent")
        top.pack(fill="x", padx=18, pady=(18, 4))
        ctk.CTkLabel(top, text=icon_text, font=("Segoe UI", 22),
                     text_color=color).pack(side="left")

        ctk.CTkLabel(card, text=str(value), font=("Segoe UI", 26, "bold"),
                     text_color=COLORS["text_dark"]).pack(anchor="w", padx=18)
        ctk.CTkLabel(card, text=title, font=FONTS["small"],
                     text_color=COLORS["text_muted"]).pack(anchor="w", padx=18, pady=(0, 18))

    def _build(self):
        summary = self.db.get_summary()
        total = summary["Total Students"]
        num_classes = len(summary["By Class"])
        male = summary["By Gender"].get("Male", 0)
        female = summary["By Gender"].get("Female", 0)

        self._stat_card(0, 0, "Total Students", total, COLORS["primary"], "🎓")
        self._stat_card(0, 1, "Classes in Use", num_classes, COLORS["secondary"], "🏫")
        self._stat_card(0, 2, "Male Students", male, COLORS["success"], "👦")
        self._stat_card(0, 3, "Female Students", female, COLORS["warning"], "👧")

        # Quick actions
        actions = ctk.CTkFrame(self, fg_color="white", corner_radius=14,
                                border_width=1, border_color=COLORS["border"])
        actions.grid(row=1, column=0, columnspan=4, padx=10, pady=(10, 10), sticky="nsew")

        ctk.CTkLabel(actions, text="Quick Actions", font=FONTS["subhead"],
                     text_color=COLORS["text_dark"]).pack(anchor="w", padx=20, pady=(18, 10))

        btn_row = ctk.CTkFrame(actions, fg_color="transparent")
        btn_row.pack(padx=20, pady=(0, 20), fill="x")

        quick = [
            ("+ Add Student", "add", COLORS["primary"]),
            ("Search Records", "search", COLORS["secondary"]),
            ("View Reports", "reports", COLORS["success"]),
            ("View Charts", "charts", COLORS["warning"]),
        ]
        for text, key, color in quick:
            ctk.CTkButton(btn_row, text=text, height=42, corner_radius=8,
                          fg_color=color, hover_color=color, font=FONTS["button"],
                          command=lambda k=key: self.navigate_callback(k) if self.navigate_callback else None
                          ).pack(side="left", padx=(0, 12))

        if total == 0:
            ctk.CTkLabel(self, text="No students yet — click 'Add Student' to get started!",
                         font=FONTS["body"], text_color=COLORS["text_muted"]).grid(
                row=2, column=0, columnspan=4, pady=20)


if __name__ == "__main__":
    ctk.set_appearance_mode("Light")
    ctk.set_default_color_theme("blue")
    Dashboard().mainloop()
