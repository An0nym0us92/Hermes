import time
import pyperclip
import pyautogui

from .cleanup import basic_cleanup
from .sound import play_sound
from .data.history_manager import HistoryManager


class HermesApp:
    def __init__(self, recorder, transcriber, config):
        self.recorder = recorder
        self.transcriber = transcriber
        self.config = config
        self.state = "IDLE"
        self._state_listeners = []

        # ---- Session Stats ----
        self.session_recordings = 0
        self.session_words = 0
        self.session_duration = 0.0
        self.session_total_wpm = 0.0

        self.recording_started_at = None

        # ---- History ----
        self.history = HistoryManager(config)

    # ---------------------------------
    # State
    # ---------------------------------

    def add_state_listener(self, callback):
        self._state_listeners.append(callback)

    def _notify_state(self):
        for callback in self._state_listeners:
            callback(self.state)

    # ---------------------------------
    # Recording Control
    # ---------------------------------

    def start_recording(self):
        if self.state != "IDLE":
            return

        play_sound("start", self.config)

        self.recording_started_at = time.time()

        self.state = "RECORDING"
        self._notify_state()

        self.recorder.start()

    def stop_recording(self):
        if self.state != "RECORDING":
            return

        play_sound("stop", self.config)

        self.state = "PROCESSING"
        self._notify_state()

        audio = self.recorder.stop()

        if audio is None:
            self.state = "IDLE"
            self._notify_state()
            return

        self.transcriber.submit(
            audio,
            lambda t, e: self._on_transcription(t, e)
        )

    # ---------------------------------
    # Transcription Complete
    # ---------------------------------

    def _on_transcription(self, text, error):
        if error:
            play_sound("error", self.config)
            self.state = "IDLE"
            self._notify_state()
            return

        if not text:
            self.state = "IDLE"
            self._notify_state()
            return

        text = basic_cleanup(text)

        duration = 0
        if self.recording_started_at:
            duration = time.time() - self.recording_started_at

        word_count = len(text.split())
        wpm = 0
        if duration > 0:
            wpm = word_count / (duration / 60)

        # ---- Update Session Stats ----
        self.session_recordings += 1
        self.session_words += word_count
        self.session_duration += duration
        self.session_total_wpm += wpm

        # ---- Save to History ----
        self.history.append(text, duration)

        # ---- Clipboard + Paste ----
        pyperclip.copy(text)
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.10)
        play_sound("done", self.config)

        self.state = "IDLE"
        self._notify_state()

    # ---------------------------------
    # Stats Accessors
    # ---------------------------------

    def get_session_stats(self):
        avg_wpm = 0
        if self.session_recordings > 0:
            avg_wpm = self.session_total_wpm / self.session_recordings

        return {
            "recordings": self.session_recordings,
            "words": self.session_words,
            "duration_sec": round(self.session_duration, 2),
            "avg_wpm": round(avg_wpm, 2)
        }

    def get_today_stats(self):
        from datetime import datetime

        data = self.history.get_all()
        today = datetime.now().date()

        recordings = 0
        words = 0
        duration = 0.0
        total_wpm = 0.0

        for entry in data:
            ts = datetime.fromisoformat(entry["timestamp"]).date()
            if ts == today:
                recordings += 1
                words += entry["word_count"]
                duration += entry["duration_sec"]
                total_wpm += entry["wpm"]

        avg_wpm = 0
        if recordings > 0:
            avg_wpm = total_wpm / recordings

        return {
            "recordings": recordings,
            "words": words,
            "duration_sec": round(duration, 2),
            "avg_wpm": round(avg_wpm, 2)
        }

    # ---------------------------------
    # Toggle
    # ---------------------------------

    def toggle_recording(self):
        if self.state == "IDLE":
            self.start_recording()
        elif self.state == "RECORDING":
            self.stop_recording()