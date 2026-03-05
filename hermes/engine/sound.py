"""
sound.py

Audio feedback system for Hermes.

This module plays short sound effects that indicate
application events such as:

• boot
• recording start
• recording stop
• transcription complete
• error

Sound playback respects user configuration flags stored
in config.json.
"""

import winsound
from hermes.core.paths import SOUNDS_DIR


# ---------------------------------------------------------
# SOUND FILE MAP
# ---------------------------------------------------------

SOUNDS = {
    "boot": "boot.wav",
    "start": "start.wav",
    "stop": "stop.wav",
    "done": "done.wav",
    "error": "error.wav",
}


# ---------------------------------------------------------
# PLAY SOUND
# ---------------------------------------------------------

def play_sound(name, config=None):
    """
    Play a Hermes sound effect.

    Parameters
    ----------
    name : str
        Logical sound name (boot/start/stop/etc)

    config : Config
        Configuration object used to check whether
        sound playback is enabled.
    """

    if not config:
        return

    # Global sound enable flag
    if not config.get("sound_enabled", True):
        return

    # Individual sound flags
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

    path = SOUNDS_DIR / filename

    if not path.exists():
        return

    try:
        winsound.PlaySound(str(path), winsound.SND_FILENAME | winsound.SND_ASYNC)
    except Exception:
        pass