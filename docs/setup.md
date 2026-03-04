# Hermes Setup (Windows)

## Requirements

- Python 3.11+
- FFmpeg installed
- Virtual environment recommended

---

## Installation

1. Clone repository

2. Create virtual environment:

   python -m venv venv

3. Activate:

   venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

---

## Run

python main.py

---

## Notes

- Whisper model loads at startup.
- First run may take longer.
- System tray icon appears after launch.
- Use configured hotkey to start/stop recording.

---

## Known Behaviors

- Screenshot tools may temporarily hide the pill (Windows layered window behavior).
- FFT visualization is visual-only.
- Sequential transcription only (no streaming).