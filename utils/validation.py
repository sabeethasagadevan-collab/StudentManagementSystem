"""
utils/validation.py
--------------------
Small, dependency-free validators used by every form in the app.
Each function returns (is_valid: bool, message: str) so the calling
UI code can show a precise error to the user.
"""

import re


def validate_not_empty(value: str, field_name: str = "Field"):
    if value is None or str(value).strip() == "":
        return False, f"{field_name} cannot be empty."
    return True, ""


def validate_name(value: str):
    value = value.strip()
    if not value:
        return False, "Name cannot be empty."
    if not re.match(r"^[A-Za-z .'-]{2,50}$", value):
        return False, "Name should only contain letters and be 2-50 characters."
    return True, ""


def validate_roll_number(value: str):
    value = value.strip()
    if not value:
        return False, "Roll number cannot be empty."
    if not re.match(r"^[A-Za-z0-9-]{1,20}$", value):
        return False, "Roll number can only contain letters, numbers and hyphens."
    return True, ""


def validate_age(value: str):
    value = value.strip()
    if not value.isdigit():
        return False, "Age must be a number."
    age = int(value)
    if age < 3 or age > 30:
        return False, "Age must be between 3 and 30."
    return True, ""


def validate_email(value: str):
    value = value.strip()
    if value == "":
        return True, ""  # email optional
    pattern = r"^[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}$"
    if not re.match(pattern, value):
        return False, "Enter a valid email address."
    return True, ""


def validate_phone(value: str):
    value = value.strip()
    if value == "":
        return True, ""  # phone optional
    if not re.match(r"^[0-9]{10}$", value):
        return False, "Phone number must be exactly 10 digits."
    return True, ""


def validate_dropdown(value: str, field_name: str = "Field"):
    if value is None or value.strip() == "" or value == "Select":
        return False, f"Please select a {field_name}."
    return True, ""
