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

        main = QVBoxLayout(self)
        main.setContentsMargins(40, 24, 40, 30)
        main.setSpacing(22)

        title = QLabel("Model Settings")
        title.setObjectName("PageTitle")

        subtitle = QLabel(
            "Configure Whisper model behaviour."
        )
        subtitle.setStyleSheet("color:#9aa0c8")

        main.addWidget(title)
        main.addWidget(subtitle)

        # Model size

        self.model_combo = QComboBox()
        self.model_combo.addItems(["tiny","base","small","medium","large"])
        self.model_combo.setCurrentText(self.config.get("model_size"))
        self.model_combo.setFixedWidth(220)
        self.model_combo.currentTextChanged.connect(self.update_model)

        main.addLayout(self.row("Model Size", self.model_combo))

        # Compute type

        self.compute_combo = QComboBox()
        self.compute_combo.addItems(["int8","float16","float32"])
        self.compute_combo.setCurrentText(self.config.get("compute_type"))
        self.compute_combo.setFixedWidth(220)
        self.compute_combo.currentTextChanged.connect(self.update_compute)

        main.addLayout(self.row("Compute Type", self.compute_combo))

        # Beam

        self.beam_slider = QSlider(Qt.Horizontal)
        self.beam_slider.setRange(1,5)
        self.beam_slider.setValue(self.config.get("beam_size"))
        self.beam_slider.setFixedWidth(220)

        self.beam_value = QLabel(str(self.config.get("beam_size")))

        self.beam_slider.valueChanged.connect(
            lambda v:self.beam_value.setText(str(v))
        )

        self.beam_slider.sliderReleased.connect(self.update_beam)

        main.addLayout(self.beam_row())

        main.addWidget(self.divider())

        # History

        history_title = QLabel("History Settings")
        history_title.setObjectName("SectionLabel")

        main.addWidget(history_title)

        self.history_spin = QSpinBox()
        self.history_spin.setRange(1,1000)
        self.history_spin.setValue(self.config.get("history_limit"))
        self.history_spin.setFixedWidth(80)
        self.history_spin.valueChanged.connect(self.update_history)

        main.addLayout(self.history_row())

        main.addStretch()

    def row(self,text,widget):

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

        layout.addWidget(QLabel("Keep last"))
        layout.addWidget(self.history_spin)
        layout.addWidget(QLabel("transcripts"))
        layout.addStretch()

        return layout

    def divider(self):

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("color:#2f3465")

        return line

    def update_model(self,value):

        if value == self.config.get("model_size"):
            return

        self.config.set("model_size",value)
        self.config.save()

        self.restart_warning()

    def update_compute(self,value):

        if value == self.config.get("compute_type"):
            return

        self.config.set("compute_type",value)
        self.config.save()

        self.restart_warning()

    def update_beam(self):

        value = self.beam_slider.value()

        if value == self.config.get("beam_size"):
            return

        self.config.set("beam_size",value)
        self.config.save()

        self.restart_warning()

    def update_history(self,value):

        self.config.set("history_limit",value)
        self.config.save()

    def restart_warning(self):

        msg = QMessageBox(self)

        msg.setWindowTitle("Restart Required")

        msg.setText(
            "Model changes require restarting Hermes."
        )

        msg.setIcon(QMessageBox.Information)

        msg.exec()