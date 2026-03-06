from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt


class MetricCard(QWidget):

    def __init__(self, label_text):
        super().__init__()

        self.setObjectName("MetricCard")
        self.setMinimumHeight(110)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(6)

        self.label = QLabel(label_text)
        self.label.setObjectName("MetricLabel")
        self.label.setAlignment(Qt.AlignCenter)

        self.value = QLabel("0")
        self.value.setObjectName("MetricValue")
        self.value.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.label)
        layout.addWidget(self.value)

    def set_value(self, value):
        self.value.setText(str(value))