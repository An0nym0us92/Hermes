"""
bootstrap.py

This module constructs and launches the Hermes application.

Instead of placing all initialization logic inside main.py,
we isolate startup orchestration here so the runtime pipeline
is easy to understand.

Startup pipeline:

main.py
    ↓
HermesBootstrap.run()
    ↓
ensure_single_instance()
initialize_engine()
initialize_hotkeys()
initialize_ui()
start Qt event loop
"""

import sys
import time

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QSharedMemory

from hermes.core.config import Config

from hermes.engine.audio import AudioRecorder
from hermes.engine.transcriber import Transcriber
from hermes.engine.app import HermesApp
from hermes.engine.hotkeys import HotkeyManager

from hermes.ui.tray import HermesTray
from hermes.ui.pill import HermesPill
from hermes.ui.bridge import EngineBridge


class HermesBootstrap:
    """
    HermesBootstrap wires together every major component
    required to run Hermes.

    Responsibilities:

    • enforce single-instance execution
    • construct backend engine
    • start hotkey listener
    • construct UI components
    • launch Qt event loop
    """

    def __init__(self):

        # Used for model load time measurement
        self.start_time = time.time()

        # Used to enforce single instance
        self.shared_memory = None

        # Keep references to runtime objects
        self.engine = None
        self.config = None
        self.hotkeys = None

        # UI objects (must persist to avoid garbage collection)
        self.tray = None
        self.pill = None
        self.bridge = None

    # ------------------------------------------------
    # SINGLE INSTANCE PROTECTION
    # ------------------------------------------------

    def ensure_single_instance(self):
        """
        Prevent multiple Hermes processes from running.
        """

        self.shared_memory = QSharedMemory("HermesSingleton")

        if not self.shared_memory.create(1):
            print("Hermes already running.")
            sys.exit(0)

    # ------------------------------------------------
    # ENGINE INITIALIZATION
    # ------------------------------------------------

    def initialize_engine(self):
        """
        Construct backend runtime components.
        """

        self.config = Config()

        recorder = AudioRecorder()

        transcriber = Transcriber(self.config)

        # Load Whisper model
        transcriber.load_model()

        print(
            "Model load time:",
            round(time.time() - self.start_time, 2),
            "seconds"
        )

        # Start transcription worker
        transcriber.start()

        # Create main engine
        self.engine = HermesApp(recorder, transcriber, self.config)

    # ------------------------------------------------
    # HOTKEY SYSTEM
    # ------------------------------------------------

    def initialize_hotkeys(self):
        """
        Start global keyboard listener.
        """

        self.hotkeys = HotkeyManager(self.engine.toggle_recording)

        self.hotkeys.start()

    # ------------------------------------------------
    # USER INTERFACE
    # ------------------------------------------------

    def initialize_ui(self, qt_app):
        """
        Construct all UI components.

        IMPORTANT:
        These objects must be stored on `self`
        otherwise Python garbage-collects them
        and they disappear.
        """

        # System tray
        self.tray = HermesTray(self.engine, qt_app)

        # Floating pill indicator
        self.pill = HermesPill(self.engine, self.config)

        # Bridge converts engine callbacks → Qt signals
        self.bridge = EngineBridge(self.engine)

        # Connect engine state updates to UI
        self.bridge.state_changed.connect(self.pill.on_state_change)

    # ------------------------------------------------
    # APPLICATION START
    # ------------------------------------------------

    def run(self):
        """
        Launch Hermes runtime.
        """

        # Prevent multiple instances
        self.ensure_single_instance()

        # Build engine
        self.initialize_engine()

        # Start hotkeys
        self.initialize_hotkeys()

        # Start Qt application
        qt_app = QApplication(sys.argv)

        from pathlib import Path
        theme_path = Path(__file__).resolve().parent / "ui" / "theme.qss"

        with open(theme_path) as f:
            qt_app.setStyleSheet(f.read())

        # Build UI
        self.initialize_ui(qt_app)

        # Enter Qt event loop
        sys.exit(qt_app.exec())