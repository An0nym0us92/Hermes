"""
app.py

Core runtime engine of the Hermes application.

HermesApp acts as the central coordinator for all major
components in the system:

AudioRecorder
    Captures microphone audio

Transcriber
    Converts speech audio → text using Whisper

Cleanup
    Applies simple text formatting rules

Clipboard + Auto Paste
    Copies transcription to clipboard and pastes it
    into the currently focused application

HistoryManager
    Stores transcripts and statistics

The HermesApp class also maintains the application
state machine and session statistics.
"""

import time
import pyperclip
import pyautogui

from .cleanup import basic_cleanup
from .sound import play_sound
from hermes.data.history_manager import HistoryManager


class HermesApp:
    """
    Central runtime engine for Hermes.

    Responsibilities:

    • Control recording start/stop
    • Coordinate audio → transcription pipeline
    • Maintain application state
    • Notify UI components of state changes
    • Track usage statistics
    • Persist transcript history
    """

    # --------------------------------------------------
    # INITIALIZATION
    # --------------------------------------------------

    def __init__(self, recorder, transcriber, config):

        # External components injected by bootstrap
        self.recorder = recorder
        self.transcriber = transcriber
        self.config = config

        # Application state machine
        self.state = "IDLE"

        # UI listeners that react to state changes
        self._state_listeners = []

        # --------------------------------------------------
        # SESSION STATISTICS
        # --------------------------------------------------

        self.session_recordings = 0
        self.session_words = 0
        self.session_duration = 0.0
        self.session_total_wpm = 0.0

        # Timestamp when recording begins
        self.recording_started_at = None

        # --------------------------------------------------
        # HISTORY STORAGE
        # --------------------------------------------------

        self.history = HistoryManager(config)

    # --------------------------------------------------
    # STATE MANAGEMENT
    # --------------------------------------------------

    def add_state_listener(self, callback):
        """
        Register a UI listener that should be notified
        whenever the engine state changes.
        """

        self._state_listeners.append(callback)

    def _notify_state(self):
        """
        Notify all registered listeners of the current state.
        """

        for callback in self._state_listeners:
            callback(self.state)

    # --------------------------------------------------
    # RECORDING CONTROL
    # --------------------------------------------------

    def start_recording(self):
        """
        Begin microphone recording.

        Transition:
            IDLE → RECORDING
        """

        if self.state != "IDLE":
            return

        play_sound("start", self.config)

        self.recording_started_at = time.time()

        self.state = "RECORDING"
        self._notify_state()

        self.recorder.start()

    def stop_recording(self):
        """
        Stop microphone recording and send audio for transcription.

        Transition:
            RECORDING → PROCESSING
        """

        if self.state != "RECORDING":
            return

        play_sound("stop", self.config)

        self.state = "PROCESSING"
        self._notify_state()

        audio = self.recorder.stop()

        # No audio captured
        if audio is None:
            self.state = "IDLE"
            self._notify_state()
            return

        # Send audio to transcription worker
        self.transcriber.submit(
            audio,
            lambda text, error: self._on_transcription(text, error)
        )

    # --------------------------------------------------
    # TRANSCRIPTION CALLBACK
    # --------------------------------------------------

    def _on_transcription(self, text, error):
        """
        Called by the Transcriber worker when transcription completes.
        """

        if error:
            play_sound("error", self.config)

            self.state = "IDLE"
            self._notify_state()

            return

        if not text:
            self.state = "IDLE"
            self._notify_state()
            return

        # --------------------------------------------------
        # TEXT CLEANUP
        # --------------------------------------------------

        text = basic_cleanup(text)

        # --------------------------------------------------
        # STATISTICS
        # --------------------------------------------------

        duration = 0

        if self.recording_started_at:
            duration = time.time() - self.recording_started_at

        word_count = len(text.split())

        wpm = 0

        if duration > 0:
            wpm = word_count / (duration / 60)

        # Update session stats
        self.session_recordings += 1
        self.session_words += word_count
        self.session_duration += duration
        self.session_total_wpm += wpm

        # --------------------------------------------------
        # HISTORY STORAGE
        # --------------------------------------------------

        self.history.append(text, duration)

        # --------------------------------------------------
        # CLIPBOARD + AUTO PASTE
        # --------------------------------------------------

        pyperclip.copy(text)

        # Simulate Ctrl+V paste into active application
        pyautogui.hotkey("ctrl", "v")

        # Small delay improves reliability
        time.sleep(0.10)

        play_sound("done", self.config)

        # Return to idle state
        self.state = "IDLE"
        self._notify_state()

    # --------------------------------------------------
    # SESSION STATISTICS
    # --------------------------------------------------

    def get_session_stats(self):
        """
        Return statistics for the current application session.
        """

        avg_wpm = 0

        if self.session_recordings > 0:
            avg_wpm = self.session_total_wpm / self.session_recordings

        return {
            "recordings": self.session_recordings,
            "words": self.session_words,
            "duration_sec": round(self.session_duration, 2),
            "avg_wpm": round(avg_wpm, 2)
        }

    # --------------------------------------------------
    # DAILY STATISTICS
    # --------------------------------------------------

    def get_today_stats(self):
        """
        Calculate statistics for today's recordings
        using stored history entries.
        """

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

    # --------------------------------------------------
    # TOGGLE RECORDING
    # --------------------------------------------------

    def toggle_recording(self):
        """
        Toggle recording state.

        IDLE → start_recording
        RECORDING → stop_recording
        """

        if self.state == "IDLE":
            self.start_recording()

        elif self.state == "RECORDING":
            self.stop_recording()