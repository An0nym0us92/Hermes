"""
history_manager.py

Persistent transcript storage system for Hermes.

Each successful transcription is stored as a history entry.
This allows Hermes to provide:

• transcript history browsing
• search
• editing and copying past entries
• statistics (words, duration, WPM)

Storage Format
--------------

Data is stored as JSON at:

    hermes/data/history.json

Each entry looks like:

{
    "timestamp": "2026-03-05T15:22:11.234123",
    "duration_sec": 4.82,
    "word_count": 12,
    "wpm": 149.4,
    "text": "Example transcript text."
}

The history size is limited by the configuration setting
`history_limit`. Older entries are discarded automatically.
"""

import json
from pathlib import Path
from datetime import datetime


class HistoryManager:
    """
    Handles reading, writing, and managing transcript history.
    """

    # --------------------------------------------------
    # INITIALIZATION
    # --------------------------------------------------

    def __init__(self, config):
        self.config = config

        # history.json lives in the same directory as this file
        base_path = Path(__file__).resolve().parent

        self.history_path = base_path / "history.json"

        # Ensure history file exists
        if not self.history_path.exists():
            self._write([])

    # --------------------------------------------------
    # INTERNAL FILE IO
    # --------------------------------------------------

    def _read(self):
        """
        Read the history JSON file.
        """

        try:
            with open(self.history_path, "r", encoding="utf-8") as f:
                return json.load(f)

        except Exception:
            # Corrupted or unreadable history should not
            # crash the application.
            return []

    def _write(self, data):
        """
        Write history data to disk.
        """

        with open(self.history_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    # --------------------------------------------------
    # PUBLIC API
    # --------------------------------------------------

    def append(self, text, duration_sec):
        """
        Add a new transcript entry to history.
        """

        if not text:
            return

        # Word count
        word_count = len(text.split())

        # Words per minute
        wpm = 0

        if duration_sec > 0:
            wpm = round(word_count / (duration_sec / 60), 2)

        entry = {
            "timestamp": datetime.now().isoformat(),
            "duration_sec": round(duration_sec, 2),
            "word_count": word_count,
            "wpm": wpm,
            "text": text
        }

        data = self._read()

        data.append(entry)

        # Enforce history limit
        limit = self.config.get("history_limit", 20)

        if len(data) > limit:
            data = data[-limit:]

        self._write(data)

    def get_all(self):
        """
        Return all history entries.
        """

        return self._read()

    def clear(self):
        """
        Delete all stored history entries.
        """

        self._write([])

    def delete(self, index):
        """
        Delete a single history entry by index.
        """

        data = self._read()

        if 0 <= index < len(data):
            del data[index]
            self._write(data)