"""
add_student.py
---------------
Form frame to add a new student record. Validates every field before
writing to the database and gives inline (not popup-blocking) feedback.
"""

import customtkinter as ctk
from config import COLORS, FONTS, CLASS_OPTIONS, SECTION_OPTIONS, GENDER_OPTIONS, GRADE_OPTIONS
from utils.validation import (validate_name, validate_roll_number, validate_age,
                               validate_email, validate_phone, validate_dropdown)
from utils.helpers import show_toast


class AddStudentFrame(ctk.CTkFrame):
    def __init__(self, parent, db):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.fields = {}
        self._build()

    def _card(self):
        card = ctk.CTkScrollableFrame(self, fg_color="white", corner_radius=14,
                                       border_width=1, border_color=COLORS["border"])
        card.pack(fill="both", expand=True)
        return card

    def _labeled_entry(self, parent, label, placeholder=""):
        ctk.CTkLabel(parent, text=label, font=FONTS["small"],
                     text_color=COLORS["text_muted"]).pack(anchor="w", pady=(12, 2))
        entry = ctk.CTkEntry(parent, placeholder_text=placeholder, height=40, corner_radius=8)
        entry.pack(fill="x")
        return entry

    def _labeled_dropdown(self, parent, label, options):
        ctk.CTkLabel(parent, text=label, font=FONTS["small"],
                     text_color=COLORS["text_muted"]).pack(anchor="w", pady=(12, 2))
        var = ctk.StringVar(value="Select")
        dropdown = ctk.CTkOptionMenu(parent, values=options, variable=var, height=40, corner_radius=8)
        dropdown.pack(fill="x")
        return var

    def _build(self):
        ctk.CTkLabel(self, text="Enter Student Details", font=FONTS["subhead"],
                     text_color=COLORS["text_dark"]).pack(anchor="w", pady=(0, 10))

        card = self._card()
        grid = ctk.CTkFrame(card, fg_color="transparent")
        grid.pack(fill="both", expand=True, padx=20, pady=10)
        grid.grid_columnconfigure((0, 1), weight=1)

        col1 = ctk.CTkFrame(grid, fg_color="transparent")
        col1.grid(row=0, column=0, sticky="nsew", padx=(0, 20))
        col2 = ctk.CTkFrame(grid, fg_color="transparent")
        col2.grid(row=0, column=1, sticky="nsew")

        self.fields["name"] = self._labeled_entry(col1, "Full Name *", "e.g. Priya Kumar")
        self.fields["roll_number"] = self._labeled_entry(col1, "Roll Number *", "e.g. 21CS045")
        self.fields["age"] = self._labeled_entry(col1, "Age *", "e.g. 15")
        self.fields["email"] = self._labeled_entry(col1, "Email (optional)", "student@email.com")
        self.fields["phone"] = self._labeled_entry(col1, "Phone (optional)", "10 digit number")

        self.fields["student_class"] = self._labeled_dropdown(col2, "Class *", CLASS_OPTIONS)
        self.fields["section"] = self._labeled_dropdown(col2, "Section *", SECTION_OPTIONS)
        self.fields["gender"] = self._labeled_dropdown(col2, "Gender *", GENDER_OPTIONS)
        self.fields["grade"] = self._labeled_dropdown(col2, "Grade *", GRADE_OPTIONS)
        self.fields["address"] = self._labeled_entry(col2, "Address (optional)", "Street, City")

        self.error_label = ctk.CTkLabel(card, text="", text_color=COLORS["danger"], font=FONTS["small"])
        self.error_label.pack(anchor="w", padx=20, pady=(4, 0))

        btn_row = ctk.CTkFrame(card, fg_color="transparent")
        btn_row.pack(fill="x", padx=20, pady=20)
        ctk.CTkButton(btn_row, text="Save Student", height=42, corner_radius=8,
                      fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
                      font=FONTS["button"], command=self._save).pack(side="left")
        ctk.CTkButton(btn_row, text="Clear Form", height=42, corner_radius=8,
                      fg_color="transparent", border_width=1, border_color=COLORS["border"],
                      text_color=COLORS["text_dark"], hover_color=COLORS["bg_light"],
                      font=FONTS["button"], command=self._clear).pack(side="left", padx=10)

    def _clear(self):
        for key, field in self.fields.items():
            if isinstance(field, ctk.CTkEntry):
                field.delete(0, "end")
            elif isinstance(field, ctk.StringVar):
                field.set("Select")
        self.error_label.configure(text="")

    def _save(self):
        data = {}
        for key, field in self.fields.items():
            data[key] = field.get() if isinstance(field, (ctk.CTkEntry,)) else field.get()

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

        if self.db.roll_number_exists(data["roll_number"]):
            self.error_label.configure(text="A student with this roll number already exists.")
            return

        self.error_label.configure(text="")
        self.db.add_student(data)
        show_toast(self.winfo_toplevel(), f"Student '{data['name']}' added successfully!", kind="success")
        self._clear()
