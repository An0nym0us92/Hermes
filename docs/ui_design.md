# UI Design

Hermes intentionally uses a **minimal interface**.

The goal is to behave like a background utility rather than a traditional application.

---

# UI Components

Hermes has three visible UI elements.

```
System Tray
Floating Pill
Settings Window
```

---

# System Tray

File:

```
ui/tray.py
```

Purpose:

• background control of Hermes
• quick access to settings
• start/stop recording
• exit application

The tray ensures Hermes remains accessible without occupying screen space.

---

# Floating Pill

File:

```
ui/pill.py
```

The pill is a small floating visual indicator that appears during recording.

States:

```
IDLE
RECORDING
PROCESSING
```

### Recording Mode

Shows:

• microphone activity bars
• glow animation
• Hermes icon

The animation responds to real-time audio FFT levels.

---

### Processing Mode

Shows:

• animated glow pulse
• Hermes icon
• beam animation

This indicates Whisper is currently transcribing.

---

# Settings Window

File:

```
ui/settings.py
```

Contains four sections:

```
Home
Configuration
Sound
History
```

---

### Home Page

Displays statistics:

```
Words today
Recordings today
Session words
Average WPM
```

---

### Configuration Page

Allows adjustment of:

```
Microphone
Model size
Compute type
Beam size
History limit
```

Model changes require restarting Hermes.

---

### Sound Page

Controls sound feedback events:

```
Boot
Start recording
Stop recording
Transcription complete
Error
```

Preview buttons allow testing each sound.

---

### History Page

Displays previously recorded transcripts.

Features:

• search transcripts
• preview text
• copy edited text
• clear history

---

# Design Philosophy

Hermes UI follows three principles.

### Minimal presence

The interface appears only when necessary.

### Clear feedback

Visual and audio signals indicate system state.

### Non-intrusive workflow

The user should focus on speaking, not managing the tool.

---

# Why the Pill Exists

Most dictation tools rely on visible recording windows.

Hermes instead uses a **small animated indicator**.

Advantages:

• minimal screen obstruction
• clear recording feedback
• visually distinctive interaction
