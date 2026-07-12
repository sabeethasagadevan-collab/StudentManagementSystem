"""
update_student.py
------------------
Two-step update flow:
  1. Search/select a student from a table.
  2. Edit their details in a form pre-filled with existing data, then save.
"""

import customtkinter as ctk
import tkinter.ttk as ttk
from config import COLORS, FONTS, CLASS_OPTIONS, SECTION_OPTIONS, GENDER_OPTIONS, GRADE_OPTIONS
from utils.validation import (validate_name, validate_roll_number, validate_age,
                               validate_email, validate_phone, validate_dropdown)
from utils.helpers import show_toast, style_treeview


class UpdateStudentFrame(ctk.CTkFrame):
    def __init__(self, parent, db):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.selected_id = None
        self.fields = {}
        self._build()

    def _build(self):
        self.search_bar = ctk.CTkEntry(self, placeholder_text="Type name or roll number to filter...",
                                        height=40, corner_radius=8)
        self.search_bar.pack(fill="x", pady=(0, 10))
        self.search_bar.bind("<KeyRelease>", lambda e: self._refresh_table())

        table_card = ctk.CTkFrame(self, fg_color="white", corner_radius=14,
                                   border_width=1, border_color=COLORS["border"], height=220)
        table_card.pack(fill="x", pady=(0, 10))
        table_card.pack_propagate(False)

        style_treeview()
        columns = ("name", "roll_number", "student_class", "section", "gender", "grade")
        self.tree = ttk.Treeview(table_card, columns=columns, show="headings", height=8)
        for col, label in zip(columns, ["Name", "Roll No", "Class", "Section", "Gender", "Grade"]):
            self.tree.heading(col, text=label)
            self.tree.column(col, width=110)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self._on_select)

        self.form_card = ctk.CTkScrollableFrame(self, fg_color="white", corner_radius=14,
                                                  border_width=1, border_color=COLORS["border"])
        self.form_card.pack(fill="both", expand=True)

        self.placeholder_label = ctk.CTkLabel(
            self.form_card, text="Select a student above to edit their details.",
            font=FONTS["body"], text_color=COLORS["text_muted"])
        self.placeholder_label.pack(pady=40)

        self._refresh_table()

    def _refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        keyword = self.search_bar.get()
        students = self.db.search_students(keyword) if keyword else self.db.get_all_students()
        for s in students:
            self.tree.insert("", "end", iid=s["id"], values=(
                s.get("name", ""), s.get("roll_number", ""), s.get("student_class", ""),
                s.get("section", ""), s.get("gender", ""), s.get("grade", "")))

    def _on_select(self, event):
        selection = self.tree.selection()
        if not selection:
            return
        self.selected_id = selection[0]
        student = self.db.get_student_by_id(self.selected_id)
        if student:
            self._build_edit_form(student)

    def _labeled_entry(self, parent, label, value=""):
        ctk.CTkLabel(parent, text=label, font=FONTS["small"],
                     text_color=COLORS["text_muted"]).pack(anchor="w", pady=(12, 2))
        entry = ctk.CTkEntry(parent, height=40, corner_radius=8)
        entry.insert(0, value)
        entry.pack(fill="x")
        return entry

    def _labeled_dropdown(self, parent, label, options, value=""):
        ctk.CTkLabel(parent, text=label, font=FONTS["small"],
                     text_color=COLORS["text_muted"]).pack(anchor="w", pady=(12, 2))
        var = ctk.StringVar(value=value if value in options else "Select")
        dropdown = ctk.CTkOptionMenu(parent, values=options, variable=var, height=40, corner_radius=8)
        dropdown.pack(fill="x")
        return var

    def _build_edit_form(self, student):
        for widget in self.form_card.winfo_children():
            widget.destroy()
        self.fields = {}

        ctk.CTkLabel(self.form_card, text=f"Editing: {student.get('name')} ({student.get('roll_number')})",
                     font=FONTS["subhead"], text_color=COLORS["text_dark"]).pack(anchor="w", padx=20, pady=(15, 5))

        grid = ctk.CTkFrame(self.form_card, fg_color="transparent")
        grid.pack(fill="both", expand=True, padx=20, pady=10)
        grid.grid_columnconfigure((0, 1), weight=1)

        col1 = ctk.CTkFrame(grid, fg_color="transparent")
        col1.grid(row=0, column=0, sticky="nsew", padx=(0, 20))
        col2 = ctk.CTkFrame(grid, fg_color="transparent")
        col2.grid(row=0, column=1, sticky="nsew")

        self.fields["name"] = self._labeled_entry(col1, "Full Name *", student.get("name", ""))
        self.fields["roll_number"] = self._labeled_entry(col1, "Roll Number *", student.get("roll_number", ""))
        self.fields["age"] = self._labeled_entry(col1, "Age *", student.get("age", ""))
        self.fields["email"] = self._labeled_entry(col1, "Email", student.get("email", ""))
        self.fields["phone"] = self._labeled_entry(col1, "Phone", student.get("phone", ""))

        self.fields["student_class"] = self._labeled_dropdown(col2, "Class *", CLASS_OPTIONS, student.get("student_class", ""))
        self.fields["section"] = self._labeled_dropdown(col2, "Section *", SECTION_OPTIONS, student.get("section", ""))
        self.fields["gender"] = self._labeled_dropdown(col2, "Gender *", GENDER_OPTIONS, student.get("gender", ""))
        self.fields["grade"] = self._labeled_dropdown(col2, "Grade *", GRADE_OPTIONS, student.get("grade", ""))
        self.fields["address"] = self._labeled_entry(col2, "Address", student.get("address", ""))

        self.error_label = ctk.CTkLabel(self.form_card, text="", text_color=COLORS["danger"], font=FONTS["small"])
        self.error_label.pack(anchor="w", padx=20, pady=(4, 0))

        ctk.CTkButton(self.form_card, text="Save Changes", height=42, corner_radius=8,
                      fg_color=COLORS["success"], hover_color="#16A34A",
                      font=FONTS["button"], command=self._save).pack(anchor="w", padx=20, pady=20)

    def _save(self):
        data = {key: field.get() for key, field in self.fields.items()}

        validations = [
            validate_name(data["name"]),
            validate_roll_number(data["roll_number"]),
            validate_age(data["age"]),
            validate_email(data["email"]),
            validate_phone(data["phone"]),
            validate_dropdown(data["student_class"], "class"),
            validate_dropdown(data["section"], "section"),
            validate_dropdown(data["gender"], "gender"),
            validate_dropdown(data["grade"], "grade"),
        ]
        for is_valid, message in validations:
            if not is_valid:
                self.error_label.configure(text=message)
                return

        if self.db.roll_number_exists(data["roll_number"], exclude_id=self.selected_id):
            self.error_label.configure(text="Another student already uses this roll number.")
            return

        self.db.update_student(self.selected_id, data)
        show_toast(self.winfo_toplevel(), "Student updated successfully!", kind="success")
        self._refresh_table()
