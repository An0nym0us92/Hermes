# Hermes

Hermes is a **local speech-to-text desktop assistant** designed for fast, frictionless dictation.

It records microphone audio, transcribes speech using **local Whisper models**, performs lightweight cleanup, and automatically pastes the result into the active application.

The goal of Hermes is simple:

> Speak.
> Hermes writes.

All transcription happens **locally** — no cloud APIs, no network latency, and no privacy concerns.

Hermes was built as a **minimal background tool**, not a full productivity suite. It should feel like a system utility that quietly turns speech into text.

---

# Features

• **Local speech-to-text using Faster-Whisper**
• **Instant dictation workflow** (record → transcribe → paste)
• **Floating recording indicator (pill UI)**
• **System tray controls**
• **Global hotkey activation**
• **Automatic clipboard paste**
• **Session and daily statistics**
• **Persistent transcript history**
• **Configurable sound notifications**

Hermes is designed to stay out of the way and **only appear when needed**.

---

# Architecture

Hermes follows a layered architecture to keep the system understandable and maintainable.

```
UI Layer
    pill.py
    tray.py
    settings.py
    bridge.py

Engine Layer
    app.py
    audio.py
    transcriber.py
    cleanup.py
    hotkeys.py
    sound.py

Core Layer
    config.py
    paths.py

Data Layer
    history_manager.py
```

Each layer has a clearly defined responsibility.

| Layer  | Responsibility                     |
| ------ | ---------------------------------- |
| UI     | User interface and interaction     |
| Engine | Runtime pipeline and orchestration |
| Core   | Shared infrastructure utilities    |
| Data   | Persistence and history storage    |

This separation allows Hermes to remain **small but structurally clean**.

---

# Runtime Pipeline

When the hotkey is triggered, Hermes runs the following pipeline:

```
Hotkey
   ↓
Audio Recording
   ↓
Whisper Transcription
   ↓
Text Cleanup
   ↓
Clipboard Copy
   ↓
Auto Paste
```

All speech recognition is performed locally using **Faster-Whisper**, which provides fast inference on CPU systems.

---

# Installation

Clone the repository:

```
git clone https://github.com/yourusername/hermes.git
cd hermes
```

Create a virtual environment:

```
python -m venv venv
```

Activate it:

Windows

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

Run Hermes:

```
python main.py
```

---

# Usage

1. Start Hermes.
2. Press the **global hotkey** (default: F8 double-tap).
3. Speak.
4. Hermes transcribes and **pastes the result into the active application**.

The floating pill indicator shows the recording and processing state.

---

# Configuration

Hermes configuration is stored in:

```
config.json
```

Example settings include:

```
model_size
compute_type
beam_size
selected_mic
sound settings
history limit
UI positions
```

Settings can also be modified from the **Settings window** inside the application.

---

# Project Structure

```
hermes/
│
├── main.py
├── config.json
├── requirements.txt
│
├── hermes/
│   ├── bootstrap.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── paths.py
│   │
│   ├── engine/
│   │   ├── app.py
│   │   ├── audio.py
│   │   ├── transcriber.py
│   │   ├── cleanup.py
│   │   ├── hotkeys.py
│   │   └── sound.py
│   │
│   ├── data/
│   │   └── history_manager.py
│   │
│   └── ui/
│       ├── tray.py
│       ├── pill.py
│       ├── settings.py
│       └── bridge.py
│
└── assets/
    ├── icons/
    ├── sounds/
    └── screenshots/
```

---

# Philosophy

Hermes aims to be:

• **Local-first**
• **Minimal UI**
• **Fast startup**
• **Low friction**

The entire system is intentionally small and understandable. A dictation tool should behave like a **utility**, not a complex application.

---

# License

MIT License
