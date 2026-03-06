from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from PySide6.QtCore import Qt


class Sidebar(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(18)

        self.logo = QLabel("HERMES")
        self.logo.setObjectName("SidebarLogo")

        layout.addWidget(self.logo)

        self.buttons = []

        self.home_btn = self._create_button("Home")
        self.config_btn = self._create_button("Configuration")
        self.sound_btn = self._create_button("Sound")
        self.history_btn = self._create_button("History")

        layout.addStretch()

        self.set_active(self.home_btn)

    def _create_button(self, text):

        btn = QPushButton(text)
        btn.setObjectName("SidebarButton")
        btn.setCursor(Qt.PointingHandCursor)

        btn.clicked.connect(lambda _, b=btn: self.set_active(b))

        self.layout().addWidget(btn)
        self.buttons.append(btn)

        return btn

    def set_active(self, active_btn):

        for btn in self.buttons:
            btn.setObjectName("SidebarButton")

        active_btn.setObjectName("SidebarButtonActive")

        self.style().polish(self)