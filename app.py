from __future__ import annotations

import customtkinter as ctk

from .config import DARK, LIGHT
from .controllers import AppController
from .services import initialize_database
from .views import AppShell


class SecondBrainOS(ctk.CTk):
    def __init__(self) -> None:
        initialize_database()
        self.controller = AppController()
        snapshot = self.controller.snapshot()
        self.theme = DARK if snapshot.get("appearance", "dark") == "dark" else LIGHT
        ctk.set_appearance_mode("dark" if self.theme.name == "dark" else "light")
        ctk.set_default_color_theme("blue")
        super().__init__()
        self.title("Second Brain OS")
        self.geometry("1280x820")
        self.minsize(1040, 700)
        self.configure(fg_color=self.theme.bg)
        self.shell: AppShell | None = None
        self._loading()

    def _loading(self) -> None:
        splash = ctk.CTkFrame(self, fg_color=self.theme.bg)
        splash.pack(fill="both", expand=True)
        ctk.CTkLabel(splash, text="Second Brain OS", text_color=self.theme.text, font=ctk.CTkFont(size=40, weight="bold")).pack(pady=(220, 8))
        ctk.CTkLabel(splash, text="booting your anime productivity cockpit", text_color=self.theme.muted).pack(pady=(0, 22))
        bar = ctk.CTkProgressBar(splash, width=420, height=12, progress_color=self.theme.cyan, fg_color=self.theme.surface_2)
        bar.pack()

        def step(value: int = 0) -> None:
            bar.set(value / 100)
            if value >= 100:
                splash.destroy()
                self.shell = AppShell(self, self.controller, self.theme, self.switch_theme)
            else:
                self.after(14, lambda: step(value + 3))

        step()

    def switch_theme(self, mode: str) -> None:
        self.theme = DARK if mode == "dark" else LIGHT
        ctk.set_appearance_mode(mode)
        self.configure(fg_color=self.theme.bg)
        if self.shell:
            self.shell.destroy()
        self.shell = AppShell(self, self.controller, self.theme, self.switch_theme)
