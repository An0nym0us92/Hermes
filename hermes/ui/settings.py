from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QStackedWidget
from hermes.ui.components.sidebar import Sidebar
from hermes.ui.components.header import Header
from hermes.ui.pages.home_page import HomePage


class SettingsWindow(QWidget):

    def __init__(self, config, engine):
        super().__init__()

        self.config = config
        self.engine = engine

        self.setWindowTitle("Hermes Settings")
        self.setFixedSize(900, 600)

        main_layout = QHBoxLayout(self)

        self.sidebar = Sidebar()
        main_layout.addWidget(self.sidebar)

        content = QVBoxLayout()

        self.header = Header()
        content.addWidget(self.header)

        self.stack = QStackedWidget()

        self.home_page = HomePage()

        self.stack.addWidget(self.home_page)

        content.addWidget(self.stack)

        main_layout.addLayout(content)

        # navigation
        self.sidebar.home_btn.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.home_page)
        )