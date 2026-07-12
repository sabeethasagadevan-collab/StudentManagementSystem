"""
search_student.py
------------------
Live-search table over all students. Users can filter by "all fields"
or narrow to a specific field (name / roll number / class / gender).
Clicking a row shows a details panel on the right.
"""

import customtkinter as ctk
import tkinter.ttk as ttk
from config import COLORS, FONTS
from utils.helpers import style_treeview


class SearchStudentFrame(ctk.CTkFrame):
    def __init__(self, parent, db):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self._build()

    def _build(self):
        top = ctk.CTkFrame(self, fg_color="transparent")
        top.pack(fill="x", pady=(0, 10))

        self.search_entry = ctk.CTkEntry(top, placeholder_text="Search by name, roll number, class...",
                                          height=40, corner_radius=8)
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.search_entry.bind("<KeyRelease>", lambda e: self._refresh())

        self.field_var = ctk.StringVar(value="all")
        field_menu = ctk.CTkOptionMenu(top, values=["all", "name", "roll_number", "student_class", "gender", "grade"],
                                        variable=self.field_var, height=40, corner_radius=8,
                                        command=lambda v: self._refresh())
        field_menu.pack(side="left")

        body = ctk.CTkFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True)
        body.grid_columnconfigure(0, weight=3)
        body.grid_columnconfigure(1, weight=2)
        body.grid_rowconfigure(0, weight=1)

        table_card = ctk.CTkFrame(body, fg_color="white", corner_radius=14,
                                   border_width=1, border_color=COLORS["border"])
        table_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        style_treeview()
        columns = ("name", "roll_number", "student_class", "section", "gender", "grade")
        self.tree = ttk.Treeview(table_card, columns=columns, show="headings")
        for col, label in zip(columns, ["Name", "Roll No", "Class", "Section", "Gender", "Grade"]):
            self.tree.heading(col, text=label)
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self._show_details)

        self.detail_card = ctk.CTkFrame(body, fg_color="white", corner_radius=14,
                                         border_width=1, border_color=COLORS["border"])
        self.detail_card.grid(row=0, column=1, sticky="nsew")

        self.detail_label = ctk.CTkLabel(self.detail_card, text="Select a student to view full details.",
                                          font=FONTS["body"], text_color=COLORS["text_muted"],
                                          wraplength=260, justify="left")
        self.detail_label.pack(padx=20, pady=20, anchor="n")

        self.result_count = ctk.CTkLabel(self, text="", font=FONTS["small"], text_color=COLORS["text_muted"])
        self.result_count.pack(anchor="w", pady=(6, 0))

        self._refresh()

    def _refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        keyword = self.search_entry.get()
        field = self.field_var.get()
        students = self.db.search_students(keyword, field) if keyword else self.db.get_all_students()
        for s in students:
            self.tree.insert("", "end", iid=s["id"], values=(
                s.get("name", ""), s.get("roll_number", ""), s.get("student_class", ""),
                s.get("section", ""), s.get("gender", ""), s.get("grade", "")))
        self.result_count.configure(text=f"{len(students)} student(s) found")

    def _show_details(self, event):
        selection = self.tree.selection()
        if not selection:
            return
        student = self.db.get_student_by_id(selection[0])
        if not student:
            return

        for widget in self.detail_card.winfo_children():
            widget.destroy()

        ctk.CTkLabel(self.detail_card, text=student.get("name", ""), font=FONTS["heading"],
                     text_color=COLORS["text_dark"]).pack(anchor="w", padx=20, pady=(20, 10))

        details = [
            ("Roll Number", student.get("roll_number", "")),
            ("Class", f"{student.get('student_class', '')} - {student.get('section', '')}"),
            ("Age", student.get("age", "")),
            ("Gender", student.get("gender", "")),
            ("Grade", student.get("grade", "")),
            ("Email", student.get("email", "") or "—"),
            ("Phone", student.get("phone", "") or "—"),
            ("Address", student.get("address", "") or "—"),
            ("Added On", student.get("created_at", "")),
        ]
        for label, value in details:
            row = ctk.CTkFrame(self.detail_card, fg_color="transparent")
            row.pack(fill="x", padx=20, pady=4)
            ctk.CTkLabel(row, text=label, font=FONTS["small"],
                         text_color=COLORS["text_muted"], width=90, anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=str(value), font=FONTS["body"],
                         text_color=COLORS["text_dark"], anchor="w",
                         wraplength=160, justify="left").pack(side="left", fill="x", expand=True)
