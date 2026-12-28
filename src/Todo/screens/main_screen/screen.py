from textual.screen import Screen
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical, Container
from textual.widgets import Label


class MainScreen(Screen):
    CSS_PATH = "css/main.css"

    def compose(self) -> ComposeResult:
        with Container(id="main-menu-container"):
            with Horizontal(classes="main-menu-layout-h"):
                yield Label("Todo")

                with Horizontal():
                    yield Label("Thu, ")
                    yield Label("Dec 18, ")
                    yield Label("2026, ")
                    yield Label("14:37")

            with Horizontal(classes="main-menu-layout-h"):
                yield Label("2")

            with Horizontal(classes="main-menu-layout-h"):
                yield Label("\\[A] Add Task")
                yield Label("\\[E] Edit")
                yield Label("\\[D] Delete")
                yield Label("\\[SPACE] Toggle")
                yield Label("\\[/] Search")
                yield Label("\\[CTRL + Q] Quit")
