from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class Header(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 8, 24, 8)
        layout.setSpacing(2)

        self.title = QLabel("System Status")
        self.title.setObjectName("StatusTitle")

        self.status = QLabel("● ACTIVE")
        self.status.setObjectName("SystemStatus")

        layout.addWidget(self.title)
        layout.addWidget(self.status)

    def set_status(self, text):
        self.status.setText(text)