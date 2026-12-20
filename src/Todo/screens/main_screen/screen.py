from textual.screen import Screen
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Static


class MainScreen(Screen):
    CSS_PATH = "css/main.css"

    def compose(self) -> ComposeResult:
        with Horizontal(classes="main-layout-container"):
            with Vertical(classes="sub-layout-container"):
                yield Static("One")
                yield Static("Two")
            with Vertical(classes="sub-layout-container"):
                yield Static("Three")
                yield Static("Four")

        with Horizontal(classes="main-layout-container"):
            with Vertical(classes="sub-layout-container"):
                yield Static("Five")
                yield Static("Six")
        with Horizontal(classes="main-layout-container"):
            with Vertical(classes="sub-layout-container"):
                yield Static("Seven")
                yield Static("Eight")
