from hermes.config import Config
from hermes.audio import AudioRecorder
from hermes.transcriber import Transcriber
from hermes.app import HermesApp


def main():
    config = Config()
    recorder = AudioRecorder()
    transcriber = Transcriber(config)

    transcriber.load_model()
    transcriber.start()

    app = HermesApp(recorder, transcriber, config)

    print("Hermes ready.")
    print("Type 'r' to record, 's' to stop, 'q' to quit.")

    try:
        while True:
            cmd = input("> ").strip().lower()
            if cmd == "r":
                app.start_recording()
            elif cmd == "s":
                app.stop_recording()
            elif cmd == "q":
                break
    except KeyboardInterrupt:
        print("\nShutting down Hermes...")

    finally:
        transcriber.stop()


if __name__ == "__main__":
    main()