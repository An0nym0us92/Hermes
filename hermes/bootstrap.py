import sys
import time
from pathlib import Path

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QSharedMemory, Qt
from PySide6.QtGui import QFont

from hermes.core.config import Config

from hermes.engine.audio import AudioRecorder
from hermes.engine.transcriber import Transcriber
from hermes.engine.app import HermesApp
from hermes.engine.hotkeys import HotkeyManager

from hermes.ui.tray import HermesTray
from hermes.ui.pill import HermesPill
from hermes.ui.bridge import EngineBridge


class HermesBootstrap:

    def __init__(self):
        self.start_time = time.time()
        self.shared_memory = None

    def ensure_single_instance(self):

        self.shared_memory = QSharedMemory("HermesSingleton")

        if not self.shared_memory.create(1):
            print("Hermes already running.")
            sys.exit(0)

    def initialize_engine(self):

        config = Config()

        recorder = AudioRecorder()

        transcriber = Transcriber(config)

        transcriber.load_model()

        print(
            "Model load time:",
            round(time.time() - self.start_time, 2),
            "seconds"
        )

        transcriber.start()

        engine = HermesApp(recorder, transcriber, config)

        return engine, config

    def initialize_hotkeys(self, engine):

        hotkeys = HotkeyManager(engine.toggle_recording)
        hotkeys.start()

        return hotkeys

    def initialize_ui(self, engine, config, qt_app):

        self.tray = HermesTray(engine, qt_app)

        self.pill = HermesPill(engine, config)

        self.bridge = EngineBridge(engine)

        self.bridge.state_changed.connect(self.pill.on_state_change)

    def run(self):

        self.ensure_single_instance()

        engine, config = self.initialize_engine()

        self.initialize_hotkeys(engine)

        # Enable better font rendering
        QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
        QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)

        qt_app = QApplication(sys.argv)

        font = QFont("Segoe UI", 10)
        font.setStyleStrategy(QFont.PreferAntialias)
        qt_app.setFont(font)

        # Load UI theme
        theme_path = Path(__file__).resolve().parent / "ui" / "theme.qss"

        with open(theme_path, "r", encoding="utf-8") as f:
            qt_app.setStyleSheet(f.read())

        self.initialize_ui(engine, config, qt_app)

        sys.exit(qt_app.exec())