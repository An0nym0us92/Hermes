# Development Guide

This document explains how to run and modify Hermes locally.

---

# Requirements

Python version:

```
Python 3.11+
```

Recommended environment:

```
virtual environment (venv)
```

---

# Setup

Clone the repository:

```
git clone https://github.com/yourusername/hermes.git
cd hermes
```

Create a virtual environment:

```
python -m venv venv
```

Activate it.

Windows:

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

# Project Layout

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
│   ├── engine/
│   ├── data/
│   └── ui/
│
├── docs/
└── assets/
```

---

# Key Modules

### bootstrap.py

Responsible for application startup.

Initializes:

• configuration
• transcription engine
• hotkeys
• UI components

---

### app.py

Main runtime controller.

Handles:

• recording state
• transcription pipeline
• statistics
• history updates

---

### audio.py

Microphone recording and signal analysis.

Provides real-time input for both transcription and UI animations.

---

### transcriber.py

Wraps the Faster-Whisper model.

Runs transcription in a background thread to avoid blocking the UI.

---

### settings.py

Main configuration interface.

Allows users to change:

• model settings
• microphone
• sound preferences
• history limits

---

# Debug Mode

Hermes includes a `dev_mode` option in `config.json`.

When enabled, additional console logs may appear during runtime.

---

# Code Style

The project follows several conventions:

• clear module separation
• descriptive function names
• comments explaining system behavior
• minimal global state

Hermes aims to remain **small, readable, and hackable**.

---

# Contributing

Future improvements may include:

• UI polish
• model switching without restart
• improved audio normalization
• optional voice commands

Contributions should maintain the existing architecture and avoid unnecessary complexity.
