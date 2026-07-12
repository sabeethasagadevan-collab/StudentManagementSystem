"""
config.py
---------
Central place for all app-wide constants: colors, fonts, file paths,
window sizes and login credentials. Keeping these in one file makes the
whole UI theme-able from a single spot.
"""

import os

# ---------- PATHS ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
ICONS_DIR = os.path.join(ASSETS_DIR, "icons")
DATA_DIR = os.path.join(BASE_DIR, "data")
STUDENTS_FILE = os.path.join(DATA_DIR, "students.json")
LOGO_PATH = os.path.join(ASSETS_DIR, "logo.png")
BACKGROUND_PATH = os.path.join(ASSETS_DIR, "background.png")

# ---------- APP INFO ----------
APP_NAME = "Student Management System"
APP_VERSION = "1.0.0"

# ---------- THEME (Modern flat / glass style) ----------
APPEARANCE_MODE = "Light"          # "Light" / "Dark" / "System"
COLOR_THEME = "blue"               # customtkinter base theme

COLORS = {
    "primary":        "#4F46E5",   # Indigo
    "primary_hover":  "#4338CA",
    "secondary":      "#06B6D4",   # Cyan accent
    "success":        "#22C55E",
    "danger":         "#EF4444",
    "danger_hover":   "#DC2626",
    "warning":        "#F59E0B",
    "bg_dark":        "#111827",   # Sidebar
    "bg_light":       "#F3F4F6",   # Main content background
    "card":           "#FFFFFF",
    "text_dark":      "#111827",
    "text_light":     "#F9FAFB",
    "text_muted":     "#6B7280",
    "border":         "#E5E7EB",
}

FONTS = {
    "title":    ("Segoe UI", 26, "bold"),
    "heading":  ("Segoe UI", 18, "bold"),
    "subhead":  ("Segoe UI", 14, "bold"),
    "body":     ("Segoe UI", 13),
    "small":    ("Segoe UI", 11),
    "button":   ("Segoe UI", 13, "bold"),
}

# ---------- WINDOW SIZES ----------
LOGIN_SIZE = "900x560"
DASHBOARD_SIZE = "1200x720"

# ---------- AUTH ----------
# NOTE: For a real deployment, replace with a hashed-password DB table.
# This is a lightweight local-app login, kept simple on purpose.
ADMIN_CREDENTIALS = {
    "admin": "admin123",
}

# ---------- DROPDOWN OPTIONS ----------
CLASS_OPTIONS = [f"Class {i}" for i in range(1, 13)]
SECTION_OPTIONS = ["A", "B", "C", "D"]
GENDER_OPTIONS = ["Male", "Female", "Other"]
GRADE_OPTIONS = ["A+", "A", "B+", "B", "C+", "C", "D", "F"]
