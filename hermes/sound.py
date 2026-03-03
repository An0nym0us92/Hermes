import winsound
from pathlib import Path


BASE_PATH = Path(__file__).resolve().parent.parent / "assets" / "sounds"


def play_sound(name):
    try:
        sound_path = BASE_PATH / f"{name}.wav"
        print("Playing sound:", sound_path)
        winsound.PlaySound(str(sound_path), winsound.SND_FILENAME | winsound.SND_ASYNC)
    except Exception as e:
        print("Sound error:", e)