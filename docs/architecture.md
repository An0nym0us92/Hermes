# Hermes Architecture

Hermes is intentionally designed as a **small but well-layered system**.
The goal of the architecture is clarity: each part of the application should have a single, obvious responsibility.

The application is divided into four layers:

```
UI Layer
Engine Layer
Core Layer
Data Layer
```

Each layer depends only on the layers below it.

```
UI
 ↓
Engine
 ↓
Core
 ↓
Data
```

This keeps the application understandable and prevents tight coupling between unrelated components.

---

# High-Level System Diagram

```
Hotkey
   ↓
Hermes Engine
   ↓
Audio Recorder
   ↓
Whisper Transcriber
   ↓
Text Cleanup
   ↓
Clipboard + Auto Paste
   ↓
History Storage
```

Meanwhile, the UI observes the engine state:

```
Engine State
   ↓
Bridge (Qt Signal Adapter)
   ↓
Pill UI + Settings UI
```

---

# Layer Overview

## UI Layer

Responsible for **all user interface components**.

Files:

```
pill.py
tray.py
settings.py
bridge.py
```

### Responsibilities

• Floating recording indicator
• System tray integration
• Settings window
• Displaying statistics and history

The UI does **not contain business logic**.
Instead it listens to state updates from the engine.

The `EngineBridge` converts engine callbacks into Qt signals so the UI can react safely.

---

## Engine Layer

The **runtime brain** of Hermes.

Files:

```
app.py
audio.py
transcriber.py
cleanup.py
hotkeys.py
sound.py
```

### app.py

The central coordinator.

Responsibilities:

• start/stop recording
• manage application state
• orchestrate transcription pipeline
• update statistics
• push results to clipboard
• save history

State machine:

```
IDLE
RECORDING
PROCESSING
```

---

### audio.py

Handles microphone recording and signal analysis.

Responsibilities:

• capture microphone input
• buffer audio for Whisper
• compute loudness level
• compute frequency bands for UI visualization

The pill animation is driven by FFT band energy.

---

### transcriber.py

Handles speech recognition using **Faster-Whisper**.

Responsibilities:

• load Whisper model
• run transcription worker thread
• return transcription results asynchronously

The model is loaded once during startup.

---

### cleanup.py

Performs minimal formatting on Whisper output.

Operations include:

```
strip whitespace
capitalize first letter
ensure sentence punctuation
```

Hermes intentionally avoids heavy text manipulation.

---

### hotkeys.py

Handles global keyboard shortcuts.

A background listener detects **double-taps of the hotkey** and triggers recording.

Default behavior:

```
F8 pressed twice → toggle recording
```

---

### sound.py

Provides audio feedback for key application events.

Sound events include:

```
boot
start
stop
done
error
```

---

## Core Layer

Shared infrastructure utilities.

Files:

```
config.py
paths.py
```

### config.py

Loads and saves `config.json`.

Configuration includes:

```
model size
compute type
beam size
selected microphone
sound settings
history limit
UI positions
```

---

### paths.py

Defines canonical filesystem paths for the application.

Examples:

```
PROJECT_ROOT
ASSETS_DIR
ICONS_DIR
SOUNDS_DIR
```

Centralizing paths prevents fragile relative imports.

---

## Data Layer

Handles persistent storage.

Files:

```
history_manager.py
```

### history_manager.py

Stores transcript history in JSON format.

Each entry contains:

```
timestamp
duration_sec
word_count
wpm
text
```

History is automatically limited by the `history_limit` setting.

---

# State Machine

Hermes operates with three runtime states.

```
IDLE
RECORDING
PROCESSING
```

### IDLE

No recording is active.
The pill UI is hidden.

### RECORDING

Microphone audio is being captured.

The pill UI shows:

• microphone activity bars
• glow animation

### PROCESSING

Audio has been recorded and is being transcribed by Whisper.

The pill switches to a **processing animation** until the result returns.

---

# Design Principles

Hermes follows several guiding principles.

### Local-first

All speech recognition runs locally using Faster-Whisper.

### Minimal UI

The interface stays out of the way and only appears when needed.

### Clear architecture

Each module has a single responsibility.

### Low latency

The system is designed for quick capture and immediate paste.

---

# Why Hermes Exists

Most dictation tools are:

• cloud-based
• slow
• intrusive

Hermes explores a different philosophy:

A **local utility** that quietly converts speech to text and disappears again.

Speak.
Hermes writes.
