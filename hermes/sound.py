import winsound
from pathlib import Path


BASE_PATH = Path(__file__).resolve().parent.parent / "assets" / "sounds"


def play_sound(name):
    try:
        sound_path = BASE_PATH / f"{name}.wav"

        if not sound_path.exists():
            print(f"Sound file missing: {sound_path}")
            return

        winsound.PlaySound(
            str(sound_path),
            winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT
        )

    except Exception as e:
        print("Sound error:", e)