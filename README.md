# 🎓 Student Management System

A modern, desktop Student Management System built with **Python + CustomTkinter**,
featuring a clean UI, JSON-based storage, full CRUD operations, CSV reports, and
matplotlib-powered analytics charts — no external database server required.

---

## ✨ Features

- **Modern login screen** — split-panel branded design with show/hide password.
- **Sidebar dashboard** — fast in-app navigation between modules (no popup windows).
- **Add / Update / Search / Delete students** — full CRUD with inline validation
  and non-blocking toast notifications.
- **Reports** — class / gender / grade breakdowns, exportable to CSV.
- **Charts & Analytics** — bar and pie charts embedded directly in the UI.
- **Local JSON storage** (`data/students.json`) — no setup, no server, portable.

---

## 📁 Project Structure

```
StudentManagementSystem/
│
├── main.py                # Entry point
├── config.py               # Colors, fonts, paths, credentials
├── database.py              # JSON-backed CRUD data layer
├── login.py                 # Login screen
├── dashboard.py              # Main app shell + sidebar navigation
├── add_student.py            # Add student form
├── update_student.py          # Update student form
├── search_student.py          # Live search + details panel
├── delete_student.py          # Delete with confirmation
├── reports.py                # Summary reports + CSV export
├── charts.py                  # Matplotlib visual analytics
│
├── assets/
│   ├── logo.png
│   ├── background.png
│   └── icons/                 # Sidebar icons (dashboard, add, edit, etc.)
│
├── data/
│   └── students.json          # Auto-created on first run
│
├── utils/
│   ├── validation.py           # Field validators
│   ├── helpers.py               # UI helpers (toasts, dialogs, styling)
│   └── export.py                 # CSV/JSON export helpers
│
├── requirements.txt
└── README.md
```

---

## 🚀 Setup & Run

**1. Requirements:** Python 3.9+ (tested on 3.11)

**2. Install dependencies:**
```bash
cd StudentManagementSystem
pip install -r requirements.txt
```

**3. Run the app:**
```bash
python main.py
```

**4. Login with default credentials:**
```
Username: admin
Password: admin123
```
> Change these in `config.py` → `ADMIN_CREDENTIALS` before real use.

---

## 🖱️ How to Use

1. **Dashboard** — see quick stats (total students, classes, gender split) and jump
   to any module via quick-action buttons.
2. **Add Student** — fill the form; required fields are marked `*`. Roll numbers
   must be unique.
3. **Update Student** — filter the table, click a row, edit the pre-filled form,
   and save.
4. **Search Student** — live filter by name/roll/class/gender; click a row to see
   full details on the right.
5. **Delete Student** — select a row and confirm deletion (irreversible).
6. **Reports** — view class/gender/grade breakdowns; export the full student list
   or the summary as CSV.
7. **Charts** — visual bar/pie charts of your student data, updated automatically.

---

## 🎨 UI/UX Notes

- Built with **CustomTkinter** for a flat, modern look instead of legacy Tkinter styling.
- Consistent color system, spacing and typography defined centrally in `config.py`.
- Non-blocking **toast notifications** instead of intrusive popup message boxes.
- Styled **confirm dialogs** for destructive actions (delete).
- In-app page switching (no extra windows) for an app-like feel.
- Icons and logo are generated locally (`assets/`) — no external image dependencies.

---

## 🔧 Customization

- **Theme colors** — edit `COLORS` dict in `config.py`.
- **Fonts** — edit `FONTS` dict in `config.py`.
- **Dropdown options** (classes, sections, grades) — edit the `*_OPTIONS` lists in
  `config.py`.
- **Login credentials** — edit `ADMIN_CREDENTIALS` in `config.py`.

---

## 📝 License

Free to use and modify for personal, academic, or commercial projects.
