from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from PySide6.QtCore import Qt


class Sidebar(QWidget):
    """
    Left navigation panel for Settings window.
    """

    def __init__(self):
        super().__init__()

        self.setFixedWidth(220)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(10)

        logo = QLabel("HERMES")
        logo.setObjectName("SidebarLogo")
        logo.setAlignment(Qt.AlignLeft)

        layout.addWidget(logo)
        layout.addSpacing(20)

        self.home_btn = QPushButton("Home")
        self.config_btn = QPushButton("Configuration")
        self.sound_btn = QPushButton("Sound")
        self.history_btn = QPushButton("History")

        for btn in [
            self.home_btn,
            self.config_btn,
            self.sound_btn,
            self.history_btn
        ]:
            btn.setObjectName("SidebarButton")
            btn.setCursor(Qt.PointingHandCursor)
            layout.addWidget(btn)

        layout.addStretch()