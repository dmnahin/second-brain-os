# Second Brain OS

A desktop-first anime-inspired productivity application built with Python, CustomTkinter, SQLite, SQLAlchemy, and an MVC-style modular structure.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

The SQLite database is created automatically at `data/second_brain_os.db`.

## Features

- Dashboard with live summaries, progress, upcoming items, and assistant cards
- Smart Calendar
- Task Manager
- Habit Tracker
- Notes
- Goal Tracker
- Pomodoro Timer
- Expense Tracker
- Study Planner
- Reminder System
- Analytics Dashboard
- Settings with dark/light mode

The data layer uses repositories over SQLAlchemy models, with a migration service prepared for future schema changes and cloud-sync adapters.
