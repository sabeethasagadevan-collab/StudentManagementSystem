"""
charts.py
---------
Visual analytics using matplotlib embedded directly inside the
CustomTkinter frame via FigureCanvasTkAgg (no popup windows).
"""

import customtkinter as ctk
import matplotlib
matplotlib.use("Agg")  # rendering handled by FigureCanvasTkAgg, not a GUI backend
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from config import COLORS, FONTS


PALETTE = ["#4F46E5", "#06B6D4", "#22C55E", "#F59E0B", "#EF4444", "#8B5CF6", "#EC4899", "#14B8A6"]


class ChartsFrame(ctk.CTkFrame):
    def __init__(self, parent, db):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self._build()

    def _build(self):
        summary = self.db.get_summary()

        if summary["Total Students"] == 0:
            ctk.CTkLabel(self, text="No data yet — add some students to see charts here.",
                         font=FONTS["body"], text_color=COLORS["text_muted"]).pack(pady=60)
            return

        grid = ctk.CTkFrame(self, fg_color="transparent")
        grid.pack(fill="both", expand=True)
        grid.grid_columnconfigure((0, 1), weight=1)
        grid.grid_rowconfigure(0, weight=1)

        self._chart_card(grid, "Students per Class", summary["By Class"], "bar", 0, 0)
        self._chart_card(grid, "Gender Distribution", summary["By Gender"], "pie", 0, 1)
        self._chart_card(grid, "Grade Distribution", summary["By Grade"], "bar", 1, 0)
        self._chart_card(grid, "Class Share", summary["By Class"], "pie", 1, 1)
        grid.grid_rowconfigure(1, weight=1)

    def _chart_card(self, parent, title, data: dict, kind: str, row, col):
        card = ctk.CTkFrame(parent, fg_color="white", corner_radius=14,
                             border_width=1, border_color=COLORS["border"])
        card.grid(row=row, column=col, sticky="nsew", padx=8, pady=8)

        ctk.CTkLabel(card, text=title, font=FONTS["subhead"],
                     text_color=COLORS["text_dark"]).pack(anchor="w", padx=16, pady=(14, 4))

        fig = Figure(figsize=(4.2, 3), dpi=100)
        fig.patch.set_facecolor("white")
        ax = fig.add_subplot(111)

        labels = list(data.keys())
        values = list(data.values())
        colors = [PALETTE[i % len(PALETTE)] for i in range(len(labels))]

        if kind == "bar":
            ax.bar(labels, values, color=colors)
            ax.set_facecolor("white")
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            ax.tick_params(axis="x", labelrotation=30, labelsize=8)
            ax.tick_params(axis="y", labelsize=8)
        else:  # pie
            ax.pie(values, labels=labels, colors=colors, autopct="%1.0f%%",
                   textprops={"fontsize": 8})
            ax.axis("equal")

        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=card)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=(0, 10))
