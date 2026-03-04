import json
from pathlib import Path
from datetime import datetime


class HistoryManager:
    def __init__(self, config):
        self.config = config

        base_path = Path(__file__).resolve().parent
        self.history_path = base_path / "history.json"

        if not self.history_path.exists():
            self._write([])

    # =========================================
    # Internal IO
    # =========================================

    def _read(self):
        try:
            with open(self.history_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []

    def _write(self, data):
        with open(self.history_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    # =========================================
    # Public API
    # =========================================

    def append(self, text, duration_sec):
        if not text:
            return

        word_count = len(text.split())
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

        limit = self.config.get("history_limit", 20)

        if len(data) > limit:
            data = data[-limit:]

        self._write(data)

    def get_all(self):
        return self._read()

    def clear(self):
        self._write([])

    def delete(self, index):
        """
        Delete entry by index (based on storage order).
        Index corresponds to get_all() order.
        """
        data = self._read()

        if 0 <= index < len(data):
            del data[index]
            self._write(data)