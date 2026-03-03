import sys
from PySide6.QtWidgets import QApplication

from hermes.config import Config
from hermes.audio import AudioRecorder
from hermes.transcriber import Transcriber
from hermes.app import HermesApp
from hermes.hotkeys import HotkeyManager
from hermes.ui.tray import HermesTray
from hermes.sound import play_sound
from hermes.ui.pill import HermesPill
from hermes.ui.bridge import EngineBridge


def main():
    config = Config()
    recorder = AudioRecorder()
    transcriber = Transcriber(config)

    transcriber.load_model()
    play_sound("done")
    transcriber.start()

    engine = HermesApp(recorder, transcriber, config)
    bridge = EngineBridge(engine)

    hotkeys = HotkeyManager(engine.toggle_recording)
    hotkeys.start()

    qt_app = QApplication(sys.argv)

    tray = HermesTray(engine, qt_app)
    pill = HermesPill(engine, config)
    bridge.state_changed.connect(pill.on_state_change)

    sys.exit(qt_app.exec())


if __name__ == "__main__":
    main()