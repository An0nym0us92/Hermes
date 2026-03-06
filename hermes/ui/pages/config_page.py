from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QComboBox,
    QSlider,
    QSpinBox,
    QMessageBox
)

from PySide6.QtCore import Qt


class ConfigPage(QWidget):

    def __init__(self, config):
        super().__init__()

        self.config = config
        self.restart_warning_shown = False

        main = QVBoxLayout(self)

        # extra space so header never clips text
        main.setContentsMargins(40, 45, 40, 30)
        main.setSpacing(25)

        # =====================================================
        # MODEL SETTINGS
        # =====================================================

        title = QLabel("Model Settings")
        title.setObjectName("PageTitle")

        subtitle = QLabel(
            "Fine-tune the performance and behavior of the underlying AI models."
        )
        subtitle.setStyleSheet("color:#9aa0c8")

        main.addWidget(title)
        main.addWidget(subtitle)

        # Model Size
        self.model_combo = QComboBox()
        self.model_combo.addItems(["tiny", "base", "small", "medium", "large"])
        self.model_combo.setCurrentText(self.config.get("model_size"))
        self.model_combo.setFixedWidth(220)

        self.model_combo.currentIndexChanged.connect(self.show_restart_warning)

        main.addLayout(self.row("Model Size", self.model_combo))

        # Compute Type
        self.compute_combo = QComboBox()
        self.compute_combo.addItems(["int8", "float16", "float32"])
        self.compute_combo.setCurrentText(self.config.get("compute_type"))
        self.compute_combo.setFixedWidth(220)

        self.compute_combo.currentIndexChanged.connect(self.show_restart_warning)

        main.addLayout(self.row("Compute Type", self.compute_combo))

        # Beam Size
        self.beam_slider = QSlider(Qt.Horizontal)
        self.beam_slider.setRange(1, 5)
        self.beam_slider.setValue(self.config.get("beam_size"))
        self.beam_slider.setFixedWidth(200)

        self.beam_value = QLabel(str(self.config.get("beam_size")))

        self.beam_slider.valueChanged.connect(
            lambda v: self.beam_value.setText(str(v))
        )

        self.beam_slider.valueChanged.connect(self.show_restart_warning)

        main.addLayout(self.beam_row())

        main.addWidget(self.divider())

        # =====================================================
        # HISTORY SETTINGS
        # =====================================================

        history_title = QLabel("History Settings")
        history_title.setObjectName("SectionLabel")

        history_sub = QLabel("Manage your local transcript storage.")
        history_sub.setStyleSheet("color:#9aa0c8")

        main.addWidget(history_title)
        main.addWidget(history_sub)

        self.history_spin = QSpinBox()
        self.history_spin.setRange(1, 1000)
        self.history_spin.setValue(self.config.get("history_limit"))
        self.history_spin.setFixedWidth(80)

        main.addLayout(self.history_row())

        main.addStretch()

    # =====================================================
    # ROW BUILDERS
    # =====================================================

    def row(self, text, widget):

        layout = QHBoxLayout()

        label = QLabel(text)

        layout.addWidget(label)
        layout.addStretch()
        layout.addWidget(widget)

        return layout

    def beam_row(self):

        layout = QHBoxLayout()

        label = QLabel("Beam Size")

        layout.addWidget(label)
        layout.addStretch()
        layout.addWidget(self.beam_slider)
        layout.addWidget(self.beam_value)

        return layout

    def history_row(self):

        layout = QHBoxLayout()

        label = QLabel("Keep last")
        suffix = QLabel("transcripts")

        layout.addWidget(label)
        layout.addWidget(self.history_spin)
        layout.addWidget(suffix)
        layout.addStretch()

        return layout

    def divider(self):

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("color:#2f3465")

        return line

    # =====================================================
    # RESTART WARNING
    # =====================================================

    def show_restart_warning(self):

        if self.restart_warning_shown:
            return

        self.restart_warning_shown = True

        msg = QMessageBox(self)
        msg.setWindowTitle("Restart Required")
        msg.setText("Changes to model settings require restarting Hermes.")
        msg.setIcon(QMessageBox.Information)
        msg.exec()