"""
reports.py
----------
Generates a summary report (totals by class / gender / grade) and lets
the user export either the raw student list or the summary as CSV.
"""

import customtkinter as ctk
import tkinter.ttk as ttk
import tkinter.filedialog as filedialog
from config import COLORS, FONTS
from utils.helpers import style_treeview, show_toast
from utils.export import export_students_to_csv, export_summary_report_csv


class ReportsFrame(ctk.CTkFrame):
    def __init__(self, parent, db):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self._build()

    def _stat_pill(self, parent, label, value):
        pill = ctk.CTkFrame(parent, fg_color=COLORS["bg_light"], corner_radius=10)
        pill.pack(side="left", padx=(0, 10), pady=4)
        ctk.CTkLabel(pill, text=str(value), font=("Segoe UI", 18, "bold"),
                     text_color=COLORS["primary"]).pack(padx=16, pady=(8, 0))
        ctk.CTkLabel(pill, text=label, font=FONTS["small"],
                     text_color=COLORS["text_muted"]).pack(padx=16, pady=(0, 8))

    def _build(self):
        summary = self.db.get_summary()

        top_card = ctk.CTkFrame(self, fg_color="white", corner_radius=14,
                                 border_width=1, border_color=COLORS["border"])
        top_card.pack(fill="x", pady=(0, 10))

        header = ctk.CTkFrame(top_card, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(16, 4))
        ctk.CTkLabel(header, text="Summary Report", font=FONTS["subhead"],
                     text_color=COLORS["text_dark"]).pack(side="left")

        pills = ctk.CTkFrame(top_card, fg_color="transparent")
        pills.pack(fill="x", padx=20, pady=(6, 16))
        self._stat_pill(pills, "Total Students", summary["Total Students"])
        self._stat_pill(pills, "Classes", len(summary["By Class"]))
        self._stat_pill(pills, "Male", summary["By Gender"].get("Male", 0))
        self._stat_pill(pills, "Female", summary["By Gender"].get("Female", 0))

        body = ctk.CTkFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True)
        body.grid_columnconfigure((0, 1, 2), weight=1)
        body.grid_rowconfigure(0, weight=1)

        self._breakdown_table(body, "By Class", summary["By Class"], 0)
        self._breakdown_table(body, "By Gender", summary["By Gender"], 1)
        self._breakdown_table(body, "By Grade", summary["By Grade"], 2)

        export_row = ctk.CTkFrame(self, fg_color="transparent")
        export_row.pack(fill="x", pady=(10, 0))

        ctk.CTkButton(export_row, text="Export Student List (CSV)", height=42, corner_radius=8,
                      fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
                      font=FONTS["button"], command=self._export_students).pack(side="left", padx=(0, 10))
        ctk.CTkButton(export_row, text="Export Summary Report (CSV)", height=42, corner_radius=8,
                      fg_color=COLORS["secondary"], hover_color="#0891B2",
                      font=FONTS["button"], command=self._export_summary).pack(side="left")

    def _breakdown_table(self, parent, title, data: dict, col):
        card = ctk.CTkFrame(parent, fg_color="white", corner_radius=14,
                             border_width=1, border_color=COLORS["border"])
        card.grid(row=0, column=col, sticky="nsew", padx=6)

        ctk.CTkLabel(card, text=title, font=FONTS["subhead"],
                     text_color=COLORS["text_dark"]).pack(anchor="w", padx=16, pady=(14, 8))

        style_treeview()
        tree = ttk.Treeview(card, columns=("key", "count"), show="headings", height=10)
        tree.heading("key", text=title.replace("By ", ""))
        tree.heading("count", text="Count")
        tree.column("key", width=110)
        tree.column("count", width=60, anchor="center")
        tree.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        for key, count in sorted(data.items(), key=lambda x: -x[1]):
            tree.insert("", "end", values=(key, count))

        if not data:
            ctk.CTkLabel(card, text="No data yet.", font=FONTS["small"],
                         text_color=COLORS["text_muted"]).pack(pady=10)

    def _export_students(self):
        students = self.db.get_all_students()
        if not students:
            show_toast(self.winfo_toplevel(), "No students to export.", kind="warning")
            return
        filepath = filedialog.asksaveasfilename(defaultextension=".csv",
                                                  filetypes=[("CSV files", "*.csv")],
                                                  initialfile="students_export.csv")
        if not filepath:
            return
        export_students_to_csv(students, filepath)
        show_toast(self.winfo_toplevel(), "Student list exported successfully!", kind="success")

    def _export_summary(self):
        summary = self.db.get_summary()
        filepath = filedialog.asksaveasfilename(defaultextension=".csv",
                                                  filetypes=[("CSV files", "*.csv")],
                                                  initialfile="summary_report.csv")
        if not filepath:
            return
        export_summary_report_csv(summary, filepath)
        show_toast(self.winfo_toplevel(), "Summary report exported successfully!", kind="success")
