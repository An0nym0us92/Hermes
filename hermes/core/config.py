"""
config.py

Central configuration manager for Hermes.

This module loads and saves the application's configuration
from the `config.json` file located in the project root.

The class provides:

• safe loading of config.json
• helper getters for commonly used values
• persistence of UI positions and user settings
"""

import json
from pathlib import Path


class Config:
    """
    Config provides access to all Hermes configuration values.

    The configuration file lives in the project root:

        project_root/config.json

    The class loads this file into memory and allows other
    modules to read and update settings safely.
    """

    def __init__(self, path=None):
        """
        Initialize configuration system.

        Parameters
        ----------
        path : optional custom config path

        Normally Hermes automatically finds config.json
        in the project root.
        """

        if path:
            self.path = Path(path)
        else:
            # config.py is inside:
            # hermes/core/config.py
            #
            # project root is therefore 2 levels above
            self.path = Path(__file__).resolve().parents[2] / "config.json"

        self.data = self._load()

    # ----------------------------------------------------
    # LOAD CONFIG
    # ----------------------------------------------------

    def _load(self):
        """
        Load configuration from disk.
        """

        if not self.path.exists():
            raise FileNotFoundError(f"config.json not found at {self.path}")

        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    # ----------------------------------------------------
    # GENERIC ACCESS
    # ----------------------------------------------------

    def get(self, key, default=None):
        """
        Generic configuration getter.

        Example:
            config.get("model_size")
        """
        return self.data.get(key, default)

    def set(self, key, value):
        """
        Generic configuration setter.
        """
        if key not in self.data:
            print(f"[Config] Unknown key ignored: {key}")
            return

        self.data[key] = value
        self.save()

    def save(self):
        """
        Persist configuration to disk.
        """

        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4)

    # ----------------------------------------------------
    # UI POSITION HELPERS
    # ----------------------------------------------------

    def get_settings_position(self):
        """
        Retrieve stored position of the settings window.
        """

        return self.data.get("ui", {}).get("settings_position")

    def set_settings_position(self, pos):
        """
        Save the settings window position.
        """

        if "ui" not in self.data:
            self.data["ui"] = {}

        self.data["ui"]["settings_position"] = pos

        self.save()

    # ----------------------------------------------------
    # MODEL SETTINGS
    # ----------------------------------------------------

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

    # ----------------------------------------------------
    # FEATURE FLAGS
    # ----------------------------------------------------

    @property
    def cleanup_enabled(self):
        return self.data.get("cleanup_enabled", True)

    @property
    def hotkey(self):
        return self.data.get("hotkey", "ctrl+space")