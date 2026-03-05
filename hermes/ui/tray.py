"""
tray.py

System tray integration for Hermes.

The tray icon provides quick access to:

• start/stop recording
• open settings window
• quit application
"""

from PySide6.QtWidgets import QSystemTrayIcon, QMenu
from PySide6.QtGui import QIcon, QAction
from PySide6.QtCore import QObject

from hermes.core.paths import ICONS_DIR
from hermes.ui.settings import SettingsWindow


class HermesTray(QObject):

    def __init__(self, app, qt_app):
        super().__init__()

        self.engine_app = app
        self.qt_app = qt_app

        # Settings window
        self.settings_window = SettingsWindow(app.config, app)

        # Create tray icon
        self.tray = QSystemTrayIcon()

        icon_path = ICONS_DIR / "hermes.ico"

        self.tray.setIcon(QIcon(str(icon_path)))
        self.tray.setToolTip("Hermes")

        # Context menu
        self.menu = QMenu()

        self.toggle_action = QAction("Start / Stop Recording")
        self.toggle_action.triggered.connect(self.engine_app.toggle_recording)

        self.settings_action = QAction("Settings")
        self.settings_action.triggered.connect(self.show_settings)

        self.quit_action = QAction("Quit")
        self.quit_action.triggered.connect(self._quit_app)

        self.menu.addAction(self.toggle_action)
        self.menu.addAction(self.settings_action)
        self.menu.addSeparator()
        self.menu.addAction(self.quit_action)

        self.tray.setContextMenu(self.menu)

        self.tray.show()

        # Left click behavior
        self.tray.activated.connect(self._handle_click)

    def _handle_click(self, reason):
        if reason == QSystemTrayIcon.Trigger:
            self.show_settings()

    def show_settings(self):
        self.settings_window.show()
        self.settings_window.raise_()
        self.settings_window.activateWindow()

    def _quit_app(self):
        self.tray.hide()
        self.qt_app.quit()