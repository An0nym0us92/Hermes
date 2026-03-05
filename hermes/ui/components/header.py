from PySide6.QtWidgets import QWidget, QHBoxLayout, QLabel
from PySide6.QtCore import Qt


class Header(QWidget):
    """
    Top header showing Hermes system state.
    """

    def __init__(self):
        super().__init__()

        self.setFixedHeight(48)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 0, 20, 0)

        self.status = QLabel("System Status: ● ACTIVE")
        self.status.setObjectName("SystemStatus")

        layout.addWidget(self.status)
        layout.addStretch()

    def set_status(self, text):
        self.status.setText(text)