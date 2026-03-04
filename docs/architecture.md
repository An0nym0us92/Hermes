# Hermes Architecture

## Overview

Hermes is a Windows-only, system-tray voice transcription utility.

It provides:
- Global hotkey activation
- Floating minimal UI (pill overlay)
- Real-time frequency visualization
- Whisper-based transcription
- Clipboard auto-copy

Hermes is designed as a lightweight local-first voice tool.

---

## High-Level Flow

1. Application boot
   - Load config
   - Preload Whisper model
   - Initialize audio recorder
   - Initialize engine
   - Initialize Qt app
   - Start system tray

2. Recording lifecycle

   IDLE
     → RECORDING (mic active)
     → PROCESSING (transcription)
     → IDLE

3. Output
   - Text copied to clipboard
   - Optional paste via Ctrl+V

---

## Core Modules

### main.py
Entry point.
Bootstraps config, engine, UI, tray, hotkeys.

### app.py
Coordinates:
- AudioRecorder
- Transcriber
- State transitions

### audio.py
- sounddevice InputStream
- 16kHz mono capture
- FFT-based analysis
- Log compression
- 5-band UI output

Exposes:
- get_level()
- get_bands()

### transcriber.py
- Loads Whisper model at startup
- Sequential transcription
- No streaming mode (v0.1)

### ui/pill.py
- Frameless floating overlay
- Dracula styling
- Fade in/out animation
- Drag + position persistence
- 5 frequency bars
- Voice-reactive glow

### ui/tray.py
- System tray icon
- Settings launcher
- Context menu

### config.py
- JSON-based config
- Persistent UI state

---

## Design Principles

- Minimal UI
- Dracula theme only
- Sequential processing only
- No feature creep
- Windows first
- CPU-light
- No streaming in v1

---

## Visual System

The pill overlay uses:
- FFT frequency split (7 internal bands)
- 5-band visible representation
- Log amplitude compression
- Per-frame scaling
- Dynamic glow proportional to loudness

Glow and waveform are visual-only and do not affect engine behavior.

---

## Current Stability

v0.1 Core:
- Stable
- No freezing
- No deadlocks
- Reliable hotkey
- Responsive UI
- Fast transcription