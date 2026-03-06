from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QStackedWidget
)

from hermes.ui.components.sidebar import Sidebar
from hermes.ui.components.header import Header

from hermes.ui.pages.home_page import HomePage
from hermes.ui.pages.config_page import ConfigPage


class SettingsWindow(QWidget):

    def __init__(self, config, engine):
        super().__init__()

        self.config = config
        self.engine = engine

        self.setWindowTitle("Hermes Settings")
        self.setFixedSize(900, 600)

        # MAIN LAYOUT
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # SIDEBAR
        self.sidebar = Sidebar()
        main_layout.addWidget(self.sidebar)

        # RIGHT SIDE CONTAINER
        right_container = QWidget()
        right_layout = QVBoxLayout(right_container)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(0)

        # HEADER
        self.header = Header()
        right_layout.addWidget(self.header)

        # PAGE STACK
        self.stack = QStackedWidget()

        self.home_page = HomePage(self.engine)
        self.config_page = ConfigPage(self.config)

        self.stack.addWidget(self.home_page)
        self.stack.addWidget(self.config_page)

        right_layout.addWidget(self.stack)

        main_layout.addWidget(right_container)

        # NAVIGATION
        self.sidebar.home_btn.clicked.connect(self.show_home)
        self.sidebar.config_btn.clicked.connect(self.show_config)

        self.show_home()

    def show_home(self):

        self.stack.setCurrentWidget(self.home_page)

        # refresh metrics every time Home opens
        self.home_page.refresh()

    def show_config(self):
        self.stack.setCurrentWidget(self.config_page)

    def closeEvent(self, event):
        event.ignore()
        self.hide()