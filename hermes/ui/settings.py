from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt


class SettingsWindow(QWidget):
    def __init__(self, config):
        super().__init__()

        self.config = config
        self.setWindowTitle("Hermes Settings")
        self.setFixedSize(500, 600)

        self.setWindowFlag(Qt.Window)

        self._restore_position()

    def _restore_position(self):
        pos = self.config.get_settings_position()
        if pos:
            self.move(pos["x"], pos["y"])
        else:
            self._center()

    def _center(self):
        screen = self.screen().geometry()
        self.move(
            screen.center().x() - self.width() // 2,
            screen.center().y() - self.height() // 2
        )

    def closeEvent(self, event):
        # Save position
        self.config.set_settings_position({
            "x": self.x(),
            "y": self.y()
        })

        event.ignore()
        self.hide()