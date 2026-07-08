from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
DB_PATH = DATA_DIR / "second_brain_os.db"


@dataclass(frozen=True)
class Theme:
    name: str
    bg: str
    surface: str
    surface_2: str
    text: str
    muted: str
    purple: str = "#8b5cf6"
    indigo: str = "#6366f1"
    pink: str = "#ec4899"
    cyan: str = "#22d3ee"
    success: str = "#34d399"
    warning: str = "#fbbf24"
    danger: str = "#fb7185"


DARK = Theme(
    name="dark",
    bg="#090b1a",
    surface="#14172b",
    surface_2="#1b2040",
    text="#f8fafc",
    muted="#a7b0c6",
)

LIGHT = Theme(
    name="light",
    bg="#f8f7ff",
    surface="#ffffff",
    surface_2="#eef2ff",
    text="#15172a",
    muted="#5f6478",
)


MODULES = [
    ("Dashboard", "dashboard"),
    ("Smart Calendar", "calendar"),
    ("Task Manager", "tasks"),
    ("Habit Tracker", "habits"),
    ("Notes", "notes"),
    ("Goal Tracker", "goals"),
    ("Pomodoro Timer", "pomodoro"),
    ("Expense Tracker", "expenses"),
    ("Study Planner", "study"),
    ("Reminder System", "reminders"),
    ("Analytics", "analytics"),
    ("Settings", "settings"),
]
