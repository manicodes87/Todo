from textual.app import App, ComposeResult
from textual.widgets import Button

from src.Todo.screens.main_screen.screen import MainScreen


class TodoApp(App):
    SCREENS = {"main_screen": MainScreen}

    def on_mount(self) -> None:
        self.push_screen("main_screen")
