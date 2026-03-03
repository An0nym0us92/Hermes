import json
from pathlib import Path


class Config:
    def __init__(self, path=None):
        if path:
            self.path = Path(path)
        else:
            # Automatically find config.json in project root
            self.path = Path(__file__).resolve().parent.parent / "config.json"

        self.data = self._load()

    def _load(self):
        if not self.path.exists():
            raise FileNotFoundError(f"config.json not found at {self.path}")
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def get(self, key, default=None):
        return self.data.get(key, default)

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4)
    
    def get_settings_position(self):
        return self.data.get("ui", {}).get("settings_position")

    def set_settings_position(self, pos):
        if "ui" not in self.data:
            self.data["ui"] = {}
        self.data["ui"]["settings_position"] = pos
        self.save()

    @property
    def model_size(self):
        return self.data.get("model_size", "small")

    @property
    def compute_type(self):
        return self.data.get("compute_type", "int8")

    @property
    def beam_size(self):
        return self.data.get("beam_size", 3)

    @property
    def language(self):
        return self.data.get("language", "en")

    @property
    def cleanup_enabled(self):
        return self.data.get("cleanup_enabled", True)

    @property
    def hotkey(self):
        return self.data.get("hotkey", "ctrl+space")