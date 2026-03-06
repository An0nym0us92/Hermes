from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel


class Header(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 10, 24, 10)
        layout.setSpacing(4)

        # Title
        self.title = QLabel("System Status")
        self.title.setObjectName("StatusTitle")

        # Status row
        status_row = QHBoxLayout()
        status_row.setSpacing(6)

        self.dot = QLabel("●")
        self.dot.setObjectName("StatusDot")

        self.status = QLabel("ACTIVE")
        self.status.setObjectName("SystemStatus")

        status_row.addWidget(self.dot)
        status_row.addWidget(self.status)
        status_row.addStretch()

        layout.addWidget(self.title)
        layout.addLayout(status_row)

    def set_status(self, text):
        self.status.setText(text)