# Hermes Architecture

Hermes is a modular voice-to-text system.

Core Philosophy:
- Separation of concerns
- Clear state transitions
- No UI logic inside core engine
- Event-driven design

## Planned Structure

hermes/
    app.py            # Application orchestrator
    audio.py          # Audio recording engine
    transcriber.py    # Whisper integration
    ui.py             # User interface layer
    hotkeys.py        # Global key listener

main.py               # Entry point

## State Machine

Idle → Recording → Processing → Idle

## Responsibilities

audio.py
- Capture microphone input
- Provide raw audio buffer

transcriber.py
- Accept audio
- Return transcription text

ui.py
- Display status
- Show dot window
- Display transcription

app.py
- Coordinate all modules
- Manage lifecycle

hotkeys.py
- Detect global toggle key