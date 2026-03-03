from hermes.config import Config
from hermes.audio import AudioRecorder
from hermes.transcriber import Transcriber
from hermes.app import HermesApp
from hermes.hotkeys import HotkeyManager


def main():
    config = Config()
    recorder = AudioRecorder()
    transcriber = Transcriber(config)

    transcriber.load_model()
    transcriber.start()

    app = HermesApp(recorder, transcriber, config)

    hotkeys = HotkeyManager(app.toggle_recording)
    hotkeys.start()

    print("Hermes running with global hotkey:", config.hotkey)
    print("Press Ctrl+C to exit.")

    try:
        while True:
            pass
    except KeyboardInterrupt:
        print("\nShutting down Hermes...")
    finally:
        hotkeys.stop()
        transcriber.stop()


if __name__ == "__main__":
    main()