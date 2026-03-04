from PySide6.QtWidgets import QSystemTrayIcon, QMenu
from PySide6.QtGui import QIcon, QAction
from PySide6.QtCore import QObject
from pathlib import Path
from hermes.ui.settings import SettingsWindow


class HermesTray(QObject):
    def __init__(self, app, qt_app):
        super().__init__()
        self.engine_app = app
        self.qt_app = qt_app
        self.settings_window = SettingsWindow(app.config)

        self.tray = QSystemTrayIcon()
        icon_path = Path(__file__).resolve().parent.parent.parent / "assets" / "icons" / "hermes.ico"
        icon = QIcon(str(icon_path))
        self.tray.setIcon(icon)
        self.tray.setToolTip("Hermes")

        # Optional but helps on some systems
        self.tray.setVisible(True)
        self.tray.setToolTip("Hermes")

        menu = QMenu()

        self.toggle_action = QAction("Start / Stop Recording")
        self.toggle_action.triggered.connect(self.engine_app.toggle_recording)

        self.settings_action = QAction("Settings")
        self.settings_action.triggered.connect(self.show_settings)

        quit_action = QAction("Quit")
        quit_action.triggered.connect(self.quit_app)

        menu.addAction(self.toggle_action)
        menu.addAction(self.settings_action)
        menu.addSeparator()
        menu.addAction(quit_action)

        self.tray.setContextMenu(menu)
        self.tray.show()
        self.tray.activated.connect(self._handle_click)

    def _handle_click(self, reason):
        if reason == QSystemTrayIcon.Trigger:
            self.show_settings()

    def show_settings(self):
        self.settings_window.show()
        self.settings_window.raise_()
        self.settings_window.activateWindow()

    def quit_app(self):
        self.qt_app.quit()