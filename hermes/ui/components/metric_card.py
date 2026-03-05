from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class MetricCard(QWidget):

    def __init__(self, label_text):
        super().__init__()

        self.setObjectName("MetricCard")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 14, 18, 14)
        layout.setSpacing(6)

        self.label = QLabel(label_text)
        self.label.setObjectName("MetricLabel")

        self.value = QLabel("0")
        self.value.setObjectName("MetricValue")

        # CRITICAL FIX — prevents the black placeholder bars
        self.label.setStyleSheet("background: transparent;")
        self.value.setStyleSheet("background: transparent;")

        layout.addWidget(self.label)
        layout.addWidget(self.value)

    def set_value(self, value):
        self.value.setText(str(value))