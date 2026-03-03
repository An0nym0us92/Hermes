import threading
import time
import pyperclip
import pyautogui

from .cleanup import basic_cleanup
from .sound import play_sound


class HermesApp:
    def __init__(self, recorder, transcriber, config):
        self.recorder = recorder
        self.transcriber = transcriber
        self.config = config
        self.state = "IDLE"
        self._state_listeners = []

    def add_state_listener(self, callback):
        self._state_listeners.append(callback)

    def _notify_state(self):
        for callback in self._state_listeners:
            callback(self.state)
            print("STATE:", self.state)

    def start_recording(self):
        play_sound("start")
        if self.state != "IDLE":
            return
        print("Recording started.")
        self.state = "RECORDING"
        self._notify_state()   
        self.recorder.start()

    def stop_recording(self):
        play_sound("stop")
        if self.state != "RECORDING":
            return

        print("Recording stopped.")
        self.state = "PROCESSING"
        self._notify_state()
        audio = self.recorder.stop()

        if audio is None:
            print("No audio captured.")
            self.state = "IDLE"
            self._notify_state()
            return

        self.transcriber.submit(audio, lambda t, e: self._on_transcription(t, e, audio))

    def _on_transcription(self, text, error, audio=None):
        if error:
            print("Transcription error:", error)
            self.state = "IDLE"
            return

        if not text:
            print("No output received.")
            self.state = "IDLE"
            return

        text = basic_cleanup(text)

        pyperclip.copy(text)
        time.sleep(0.2)
        pyautogui.hotkey("ctrl", "v")

        print("Transcription complete.")
        print("Playing done sound")
        play_sound("done")
        self.state = "IDLE"
        self._notify_state()


    def _final_fail(self, text, error):
        play_sound("error")
        print("Transcription failed twice.")
        self.state = "IDLE"

    def toggle_recording(self):
        if self.state == "IDLE":
            self.start_recording()
        elif self.state == "RECORDING":
            self.stop_recording()