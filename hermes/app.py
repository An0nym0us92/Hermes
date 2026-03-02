import threading
import time
import pyperclip
import pyautogui

from .cleanup import basic_cleanup


class HermesApp:
    def __init__(self, recorder, transcriber, config):
        self.recorder = recorder
        self.transcriber = transcriber
        self.config = config
        self.state = "IDLE"

    def start_recording(self):
        if self.state != "IDLE":
            return
        print("Recording started.")
        self.state = "RECORDING"
        self.recorder.start()

    def stop_recording(self):
        if self.state != "RECORDING":
            return

        print("Recording stopped.")
        self.state = "PROCESSING"
        audio = self.recorder.stop()

        if audio is None:
            print("No audio captured.")
            self.state = "IDLE"
            return

        self.transcriber.submit(audio, lambda t, e: self._on_transcription(t, e, audio))

    def _on_transcription(self, text, error, audio=None):
        if error:
            print("Error during transcription:", error)
            print("Retrying once...")
            self.transcriber.submit(audio, lambda t, e: self._final_fail(t, e))
            return

        if self.config.cleanup_enabled:
            text = basic_cleanup(text)

        pyperclip.copy(text)
        time.sleep(0.2)
        pyautogui.hotkey("ctrl", "v")

        print("Transcription complete.")
        self.state = "IDLE"


    def _final_fail(self, text, error):
        print("Transcription failed twice.")
        self.state = "IDLE"