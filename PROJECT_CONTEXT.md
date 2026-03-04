PROJECT NAME: Hermes
PROJECT TYPE: Windows-only system tray voice-to-text utility
STATUS: v0.1 Prototype Stable
PRIORITY: Finish v1.0 before refactor

--------------------------------------------------------
CORE INTENT
--------------------------------------------------------

Hermes is a minimal, local-first, Whisper-powered voice transcription tool.

Inspired by Superwhisper but built from scratch.

Design goals:
- Minimal UI
- Dracula theme only
- System tray resident
- Floating pill overlay
- Real-time FFT visualizer
- Sequential transcription only
- Fast post-stop response (<5 seconds)
- No streaming in v1
- Windows-first architecture

This is NOT a web app.
This is NOT SaaS yet.
This is a local desktop utility.

--------------------------------------------------------
CURRENT SYSTEM STATE (STABLE)
--------------------------------------------------------

Engine:
- Whisper model preloaded at startup
- Sequential transcription
- Manual stop only
- Clipboard auto-copy
- No parallel queue
- No streaming mode
- No mic locking issue after stop

Audio:
- sounddevice InputStream
- 16kHz mono capture
- FFT-based frequency analysis
- 7 internal bands
- 5 visible bands
- Log compression
- Per-frame scaling (NOT historical normalization)
- Smooth band motion
- get_level()
- get_bands()

UI:
- PySide6
- Frameless floating pill
- Always on top
- Fade in/out lifecycle
- Drag + persistent position
- 5-band frequency bars
- Dynamic glow proportional to loudness
- Glow during RECORDING + PROCESSING
- Fade-out on IDLE
- Dracula theme only

Tray:
- System tray icon
- Left-click: open settings
- Right-click: context menu
- ICO exists but may need multi-resolution packaging refinement

Sounds:
- start.wav
- stop.wav
- done.wav
- error.wav
- Working

Hotkey:
- Global hotkey working
- Toggle recording
- Stable

--------------------------------------------------------
CURRENT DIRECTORY STRUCTURE
--------------------------------------------------------

Root:
- main.py
- config.json
- requirements.txt
- PROJECT_CONTEXT.md
- structure_snapshot.txt
- README.md
- tests/
- docs/
- assets/
- hermes/

hermes/
- app.py
- audio.py
- cleanup.py
- config.py
- hotkeys.py
- sound.py
- transcriber.py
- ui/
    - bridge.py
    - pill.py
    - tray.py
    - settings.py

assets/
- icons/
- sounds/
- screenshots/ (non-essential)

--------------------------------------------------------
WHAT IS COMPLETE
--------------------------------------------------------

v0.1 Core Prototype Complete.

Working:
- Recording
- Transcription
- UI lifecycle
- Visualizer
- Glow
- Position persistence
- Tray behavior
- Sound feedback

System is usable daily.

--------------------------------------------------------
WHAT IS INTENTIONALLY POSTPONED
--------------------------------------------------------

- Refactor
- Unit tests
- Mic selection
- Configurable hotkey
- History panel
- Service mode
- Docker
- Cross-platform
- Streaming transcription

Do NOT introduce these unless explicitly requested.

--------------------------------------------------------
NEXT TARGET
--------------------------------------------------------

Complete v1.0.

v1.0 Goals:
- Add Hermes logo inside pill
- Slight UI spacing refinement
- Finalize tray icon
- Clean settings panel
- Minor polish
- No architecture changes

After v1.0:
Consider refactor.

--------------------------------------------------------
AI INSTRUCTIONS FOR CONTINUATION
--------------------------------------------------------

When continuing this project:

1. Do NOT refactor unless asked.
2. Do NOT redesign architecture.
3. Do NOT add new subsystems.
4. Ask for files in logical order.
5. Start from UI refinement phase.
6. Confirm behavior before modification.
7. Preserve sequential engine model.
8. Keep Dracula theme only.
9. Avoid feature creep.

If unclear:
Ask for specific file before modifying.

--------------------------------------------------------
VERSION STRATEGY
--------------------------------------------------------

v1.0 = Stable daily driver
v2.0 = Feature expansion
v3.0 = Production/SaaS evolution

Current focus: v1.0 stabilization.

--------------------------------------------------------
END OF CONTEXT
--------------------------------------------------------
We are continuing Hermes v0.1.
Ask me for the first file needed for UI refinement.