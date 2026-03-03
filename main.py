import sys
from PySide6.QtWidgets import QApplication

from hermes.config import Config
from hermes.audio import AudioRecorder
from hermes.transcriber import Transcriber
from hermes.app import HermesApp
from hermes.hotkeys import HotkeyManager
from hermes.ui.tray import HermesTray


def main():
    config = Config()
    recorder = AudioRecorder()
    transcriber = Transcriber(config)

    transcriber.load_model()
    from hermes.sound import play_sound
    play_sound("done")
    transcriber.start()

    engine = HermesApp(recorder, transcriber, config)

    hotkeys = HotkeyManager(engine.toggle_recording)
    hotkeys.start()

    qt_app = QApplication(sys.argv)

    tray = HermesTray(engine, qt_app)

    sys.exit(qt_app.exec())


if __name__ == "__main__":
    main()