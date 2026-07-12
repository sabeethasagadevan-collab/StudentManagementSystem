"""
delete_student.py
------------------
Search + select + delete flow. A destructive action, so this always
routes through the styled confirm_dialog before removing a record.
"""

import customtkinter as ctk
import tkinter.ttk as ttk
from config import COLORS, FONTS
from utils.helpers import style_treeview, confirm_dialog, show_toast


class DeleteStudentFrame(ctk.CTkFrame):
    def __init__(self, parent, db):
        super().__init__(parent, fg_color="transparent")
        self.db = db
        self.selected_id = None
        self._build()

    def _build(self):
        self.search_entry = ctk.CTkEntry(self, placeholder_text="Search by name or roll number...",
                                          height=40, corner_radius=8)
        self.search_entry.pack(fill="x", pady=(0, 10))
        self.search_entry.bind("<KeyRelease>", lambda e: self._refresh())

        table_card = ctk.CTkFrame(self, fg_color="white", corner_radius=14,
                                   border_width=1, border_color=COLORS["border"])
        table_card.pack(fill="both", expand=True, pady=(0, 10))

        style_treeview()
        columns = ("name", "roll_number", "student_class", "section", "gender", "grade")
        self.tree = ttk.Treeview(table_card, columns=columns, show="headings")
        for col, label in zip(columns, ["Name", "Roll No", "Class", "Section", "Gender", "Grade"]):
            self.tree.heading(col, text=label)
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self._on_select)

        bottom = ctk.CTkFrame(self, fg_color="transparent")
        bottom.pack(fill="x")

        self.selected_label = ctk.CTkLabel(bottom, text="No student selected.",
                                            font=FONTS["body"], text_color=COLORS["text_muted"])
        self.selected_label.pack(side="left")

        self.delete_btn = ctk.CTkButton(bottom, text="Delete Selected Student", height=42,
                                         corner_radius=8, fg_color=COLORS["danger"],
                                         hover_color=COLORS["danger_hover"], font=FONTS["button"],
                                         state="disabled", command=self._delete)
        self.delete_btn.pack(side="right")

        self._refresh()

    def _refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        keyword = self.search_entry.get()
        students = self.db.search_students(keyword) if keyword else self.db.get_all_students()
        for s in students:
            self.tree.insert("", "end", iid=s["id"], values=(
                s.get("name", ""), s.get("roll_number", ""), s.get("student_class", ""),
                s.get("section", ""), s.get("gender", ""), s.get("grade", "")))
        self.selected_id = None
        self.selected_label.configure(text="No student selected.")
        self.delete_btn.configure(state="disabled")

    def _on_select(self, event):
        selection = self.tree.selection()
        if not selection:
            return
        self.selected_id = selection[0]
        student = self.db.get_student_by_id(self.selected_id)
        if student:
            self.selected_label.configure(
                text=f"Selected: {student.get('name')} ({student.get('roll_number')})",
                text_color=COLORS["text_dark"])
            self.delete_btn.configure(state="normal")

    def _delete(self):
        if not self.selected_id:
            return
        student = self.db.get_student_by_id(self.selected_id)
        name = student.get("name", "this student") if student else "this student"

        confirmed = confirm_dialog(
            self.winfo_toplevel(), "Confirm Delete",
            f"Are you sure you want to permanently delete\n'{name}'?\nThis action cannot be undone."
        )
        if confirmed:
            self.db.delete_student(self.selected_id)
            show_toast(self.winfo_toplevel(), f"'{name}' has been deleted.", kind="success")
            self._refresh()
