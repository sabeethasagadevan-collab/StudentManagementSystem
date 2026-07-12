"""
database.py
------------
Lightweight JSON-file "database" for the Student Management System.
Kept dependency-free (no SQL server needed) while still exposing a
clean CRUD API, so the rest of the app never touches raw file I/O.
"""

import json
import os
import threading
from config import STUDENTS_FILE, DATA_DIR
from utils.helpers import generate_student_id, current_date


class Database:
    _lock = threading.Lock()

    def __init__(self):
        os.makedirs(DATA_DIR, exist_ok=True)
        if not os.path.exists(STUDENTS_FILE):
            self._write([])

    # ---------- low level ----------
    def _read(self):
        with self._lock:
            try:
                with open(STUDENTS_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return []

    def _write(self, data: list):
        with self._lock:
            with open(STUDENTS_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)

    # ---------- CRUD ----------
    def get_all_students(self) -> list:
        return self._read()

    def get_student_by_id(self, student_id: str):
        for s in self._read():
            if s["id"] == student_id:
                return s
        return None

    def add_student(self, student: dict) -> dict:
        students = self._read()
        student["id"] = generate_student_id()
        student["created_at"] = current_date()
        students.append(student)
        self._write(students)
        return student

    def update_student(self, student_id: str, updated_fields: dict) -> bool:
        students = self._read()
        for s in students:
            if s["id"] == student_id:
                s.update(updated_fields)
                self._write(students)
                return True
        return False

    def delete_student(self, student_id: str) -> bool:
        students = self._read()
        new_students = [s for s in students if s["id"] != student_id]
        if len(new_students) == len(students):
            return False
        self._write(new_students)
        return True

    def search_students(self, keyword: str, field: str = "all") -> list:
        keyword = keyword.strip().lower()
        if keyword == "":
            return self._read()

        results = []
        for s in self._read():
            if field == "all":
                haystack = " ".join(str(v).lower() for v in s.values())
                if keyword in haystack:
                    results.append(s)
            else:
                if keyword in str(s.get(field, "")).lower():
                    results.append(s)
        return results

    def roll_number_exists(self, roll_number: str, exclude_id: str = None) -> bool:
        for s in self._read():
            if s.get("roll_number", "").lower() == roll_number.lower() and s["id"] != exclude_id:
                return True
        return False

    # ---------- analytics helpers (used by reports.py / charts.py) ----------
    def get_summary(self) -> dict:
        students = self._read()
        summary = {
            "Total Students": len(students),
            "By Class": {},
            "By Gender": {},
            "By Grade": {},
        }
        for s in students:
            cls = s.get("student_class", "Unknown")
            gender = s.get("gender", "Unknown")
            grade = s.get("grade", "Unknown")
            summary["By Class"][cls] = summary["By Class"].get(cls, 0) + 1
            summary["By Gender"][gender] = summary["By Gender"].get(gender, 0) + 1
            summary["By Grade"][grade] = summary["By Grade"].get(grade, 0) + 1
        return summary
