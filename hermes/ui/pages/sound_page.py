from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QCheckBox,
    QPushButton
)

from hermes.engine.sound import play_sound


class SoundPage(QWidget):

    def __init__(self, config):
        super().__init__()

        self.config = config

        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 24, 40, 30)
        layout.setSpacing(18)

        title = QLabel("Sound Settings")
        title.setObjectName("PageTitle")
        layout.addWidget(title)

        # MASTER TOGGLE
        self.enable_sound = QCheckBox("Enable Sound")
        self.enable_sound.setChecked(self.config.get("sound_enabled", True))
        self.enable_sound.stateChanged.connect(self.toggle_master)

        layout.addWidget(self.enable_sound)

        # INDIVIDUAL TOGGLES

        self.boot_sound = QCheckBox("Boot Sound")
        self.boot_sound.setChecked(self.config.get("sound_boot", True))
        self.boot_sound.stateChanged.connect(
            lambda v: self.update_setting("sound_boot", v)
        )

        self.start_sound = QCheckBox("Start Sound")
        self.start_sound.setChecked(self.config.get("sound_start", True))
        self.start_sound.stateChanged.connect(
            lambda v: self.update_setting("sound_start", v)
        )

        self.stop_sound = QCheckBox("Stop Sound")
        self.stop_sound.setChecked(self.config.get("sound_stop", True))
        self.stop_sound.stateChanged.connect(
            lambda v: self.update_setting("sound_stop", v)
        )

        self.done_sound = QCheckBox("Done Sound")
        self.done_sound.setChecked(self.config.get("sound_done", True))
        self.done_sound.stateChanged.connect(
            lambda v: self.update_setting("sound_done", v)
        )

        self.error_sound = QCheckBox("Error Sound")
        self.error_sound.setChecked(self.config.get("sound_error", True))
        self.error_sound.stateChanged.connect(
            lambda v: self.update_setting("sound_error", v)
        )

        layout.addWidget(self.boot_sound)
        layout.addWidget(self.start_sound)
        layout.addWidget(self.stop_sound)
        layout.addWidget(self.done_sound)
        layout.addWidget(self.error_sound)

        # PREVIEW BUTTONS

        preview_row = QHBoxLayout()

        preview_row.addWidget(self.preview_button("Preview Boot", "boot"))
        preview_row.addWidget(self.preview_button("Preview Start", "start"))
        preview_row.addWidget(self.preview_button("Preview Stop", "stop"))
        preview_row.addWidget(self.preview_button("Preview Done", "done"))
        preview_row.addWidget(self.preview_button("Preview Error", "error"))

        layout.addLayout(preview_row)

        layout.addStretch()

        self.apply_master_logic()

    # -----------------------------------------------------

    def toggle_master(self, state):

        enabled = bool(state)

        self.config.set("sound_enabled", enabled)

        if not enabled:
            # remember current states
            self.prev_start = self.start_sound.isChecked()
            self.prev_stop = self.stop_sound.isChecked()
            self.prev_done = self.done_sound.isChecked()

            # cascade off
            self.start_sound.setChecked(False)
            self.stop_sound.setChecked(False)
            self.done_sound.setChecked(False)

            self.config.set("sound_start", False)
            self.config.set("sound_stop", False)
            self.config.set("sound_done", False)

        else:
            # restore previous states if they existed
            self.start_sound.setChecked(getattr(self, "prev_start", True))
            self.stop_sound.setChecked(getattr(self, "prev_stop", True))
            self.done_sound.setChecked(getattr(self, "prev_done", True))

            self.config.set("sound_start", self.start_sound.isChecked())
            self.config.set("sound_stop", self.stop_sound.isChecked())
            self.config.set("sound_done", self.done_sound.isChecked())

    # -----------------------------------------------------

    def apply_master_logic(self):

        # boot + error always allowed
        self.boot_sound.setEnabled(True)
        self.error_sound.setEnabled(True)

    # -----------------------------------------------------

    def update_setting(self, key, value):

        self.config.set(key, bool(value))

    # -----------------------------------------------------

    def preview_button(self, text, sound_type):

        btn = QPushButton(text)

        def play():
            play_sound(sound_type, self.config)

        btn.clicked.connect(play)

        return btn