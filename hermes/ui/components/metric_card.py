from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel
from PySide6.QtCore import Qt


class MetricCard(QFrame):
    """
    Small reusable card widget used on the Home page
    to display metrics like Words, Recordings, WPM, etc.
    """

    def __init__(self, label, value="0"):
        super().__init__()

        self.setObjectName("MetricCard")
        self.setMinimumWidth(160)
        self.setMinimumHeight(100)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)

        self.label = QLabel(label.upper())
        self.label.setObjectName("MetricLabel")

        self.value = QLabel(str(value))
        self.value.setObjectName("MetricValue")

        layout.addWidget(self.label)
        layout.addStretch()
        layout.addWidget(self.value)

    def set_value(self, value):
        self.value.setText(str(value))