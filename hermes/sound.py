# hermes/sound.py

import winsound
from pathlib import Path


SOUNDS = {
    "boot": "boot.wav",
    "start": "start.wav",
    "stop": "stop.wav",
    "done": "done.wav",
    "error": "error.wav",
}


def play_sound(name, config=None):
    if not config:
        return

    if not config.get("sound_enabled", True):
        return

    if name == "boot" and not config.get("sound_boot", True):
        return
    if name == "start" and not config.get("sound_start", True):
        return
    if name == "stop" and not config.get("sound_stop", True):
        return
    if name == "done" and not config.get("sound_done", True):
        return
    if name == "error" and not config.get("sound_error", True):
        return

    filename = SOUNDS.get(name)
    if not filename:
        return

    path = Path(__file__).resolve().parent.parent / "assets" / "sounds" / filename
    if not path.exists():
        return

    try:
        winsound.PlaySound(str(path), winsound.SND_FILENAME | winsound.SND_ASYNC)
    except Exception:
        pass