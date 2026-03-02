# Hermes Architecture

Hermes is a Windows-based voice-to-text system.

Version 0.1 Scope:
- Windows only
- English transcription only
- Auto-paste after transcription
- Copy to clipboard as fallback
- Global hotkey toggle
- Idle → Recording → Processing → Idle state machine

## Core Philosophy

- Modular design
- Clear state transitions
- No UI logic inside engine
- Thread-safe audio handling
- Reproducible environment

## State Machine

IDLE
  ↓ (hotkey)
RECORDING
  ↓ (hotkey)
PROCESSING
  ↓ (done)
IDLE

## Module Responsibilities

audio.py
- Capture microphone input
- Manage audio buffer

transcriber.py
- Load Whisper model
- Perform transcription
- Return plain text

hotkeys.py
- Detect global key press
- Trigger recording toggle

ui.py
- Optional visual indicator (dot)
- Show status colors

app.py
- Central coordinator
- Manage state transitions
- Handle paste + clipboard logic

main.py
- Entry point