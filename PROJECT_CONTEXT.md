# Hermes Project Context

## Current Version
v0.1 – Core Engine Working (Console Mode)

## Platform
Windows only

## Performance Target
Press stop → text pasted in under 5–6 seconds for short recordings (<20s).

Current performance:
~2 seconds for 10s speech (small + int8 model)

## Architecture Overview

State Machine:
IDLE → RECORDING → PROCESSING → IDLE

Sequential processing only.
No overlapping recordings.
Input ignored during PROCESSING.

## Engine Status

✔ Config loader implemented  
✔ Whisper model preload at startup  
✔ Sequential transcription queue  
✔ Basic text cleanup  
✔ Clipboard copy + auto-paste  
✔ Retry once on failure  
✔ Graceful shutdown  
✔ Console testing stable  

## UI Plan (Next Phase)

Using PySide6.

Components:
- System tray icon
- Frameless mini pill
- Fixed modern dark settings panel

Pill Behavior:
- Hidden by default
- Appears when recording starts
- OR user selects "Show Mini Window" from tray
- Remembers last position
- 5 second fade out after completion
- Pulsing glow during processing
- Amplitude-based visualizer during recording
- No text preview

## Sound System

- Subtle sci-fi sound effects
- Toggleable
- User theme support
- Silent mode available

## Constraints

- English only
- Manual stop only (no auto silence detection)
- No recording limit
- No live transcription (future feature)

## Next Step

Implement global hotkey system (config-driven).