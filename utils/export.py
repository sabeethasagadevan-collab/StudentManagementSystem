"""
utils/export.py
----------------
Handles exporting student data / reports to CSV or JSON so users can
open results in Excel or share them.
"""

import csv
import json
import os


def export_students_to_csv(students: list, filepath: str):
    """Writes a list of student dicts to a CSV file."""
    if not students:
        raise ValueError("No student data to export.")

    fieldnames = list(students[0].keys())
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in students:
            writer.writerow(row)

    return filepath


def export_students_to_json(students: list, filepath: str):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4)
    return filepath


def export_summary_report_csv(summary: dict, filepath: str):
    """
    summary example:
    {
        "Total Students": 50,
        "By Class": {"Class 1": 10, "Class 2": 12},
        "By Gender": {"Male": 25, "Female": 25},
    }
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for key, value in summary.items():
            if isinstance(value, dict):
                writer.writerow([key])
                for sub_key, sub_value in value.items():
                    writer.writerow(["", sub_key, sub_value])
            else:
                writer.writerow([key, value])
    return filepath
