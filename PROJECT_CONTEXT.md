# Hermes Project Context

## Current Version
v0.1 (Core Engine Development)

## Platform
Windows only

## Scope Constraints
- English only
- Auto-paste after transcription
- Clipboard fallback
- Global hotkey toggle
- Background-service design
- Modular architecture

## Folder Structure

hermes/
│
├── hermes/
│   ├── __init__.py
│   ├── app.py
│   ├── audio.py
│   ├── transcriber.py
│   ├── hotkeys.py
│   └── ui.py
│
├── docs/
│   ├── setup.md
│   ├── architecture.md
│   ├── roadmap.md
│   └── devlog.md
│
├── tests/
│
├── main.py
├── requirements.txt
└── PROJECT_CONTEXT.md

## Architecture Summary

State Machine:
IDLE → RECORDING → PROCESSING → IDLE

audio.py:
- Records audio using sounddevice
- Returns numpy buffer

transcriber.py:
- Uses faster-whisper
- Language fixed to English

app.py:
- Orchestrates state transitions
- Handles clipboard + auto-paste

hotkeys.py:
- Listens for global key
- Triggers state toggle

ui.py:
- Dot indicator (future stage)

## Active Branch
feature/core-engine

## Current Focus
Build stable audio capture + transcription engine (console only)

## Non-Goals (for now)
- Cross-platform
- Multi-language
- Plugin system
- Docker