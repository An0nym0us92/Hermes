# Speech Pipeline

This document explains how Hermes converts spoken audio into text and pastes it into the active application.

Hermes is built around a **simple linear pipeline**. Each stage performs one transformation before passing data to the next stage.

```
User Speech
   ↓
Microphone Capture
   ↓
Audio Buffer
   ↓
Whisper Transcription
   ↓
Text Cleanup
   ↓
Clipboard Copy
   ↓
Auto Paste
```

The design deliberately avoids unnecessary complexity. Each step is fast and local.

---

# Step 1: Hotkey Trigger

The pipeline begins when the user activates the global hotkey.

Default behavior:

```
Double tap F8 → Toggle recording
```

The hotkey system is implemented in:

```
engine/hotkeys.py
```

This module runs a background keyboard listener using `pynput`.

When triggered, it calls:

```
HermesApp.toggle_recording()
```

---

# Step 2: Audio Recording

The audio subsystem captures microphone input using the `sounddevice` library.

File:

```
engine/audio.py
```

Responsibilities:

• open microphone input stream
• buffer audio chunks
• compute signal level for UI animations
• compute FFT bands for the pill visualizer

While recording, audio samples are appended to an internal buffer.

Example flow:

```
Microphone
   ↓
InputStream callback
   ↓
Audio chunk
   ↓
Append to buffer
```

Recording stops when the hotkey is pressed again.

---

# Step 3: Whisper Transcription

Once recording stops, the audio buffer is sent to the transcription worker.

File:

```
engine/transcriber.py
```

Hermes uses **Faster-Whisper**, a high-performance inference engine for OpenAI’s Whisper model.

Processing steps:

```
Audio buffer
   ↓
Whisper model
   ↓
Segment decoding
   ↓
Raw transcript text
```

The model is loaded once during application startup to minimize latency.

Typical load time:

```
~1–3 seconds
```

---

# Step 4: Text Cleanup

Whisper output can be slightly inconsistent. Hermes performs minimal formatting.

File:

```
engine/cleanup.py
```

Current cleanup rules:

• remove leading/trailing whitespace
• capitalize first letter
• ensure ending punctuation

Example:

```
input  → "hello world"
output → "Hello world."
```

The goal is **light formatting without altering meaning**.

---

# Step 5: Clipboard Copy

The processed text is copied to the system clipboard.

Library used:

```
pyperclip
```

This makes the transcription immediately available to any application.

---

# Step 6: Automatic Paste

After copying the text, Hermes simulates a paste command.

Library used:

```
pyautogui
```

Equivalent to:

```
Ctrl + V
```

This pastes the transcript into whichever application currently has focus.

---

# Step 7: History Storage

Each transcript is stored in a local history file.

File:

```
data/history.json
```

Managed by:

```
data/history_manager.py
```

Each entry contains:

```
timestamp
duration_sec
word_count
wpm
text
```

History enables:

• transcript browsing
• statistics calculation
• editing and copying previous entries

---

# Pipeline Timing

Typical runtime behavior:

```
Recording latency:     real-time
Transcription time:    ~0.5–2 seconds
Paste delay:           ~100 ms
```

The entire process is optimized to feel **near-instant**.

---

# Why the Pipeline is Simple

Hermes deliberately avoids complex NLP processing.

Reasons:

• Whisper already performs strong language modeling
• extra processing increases latency
• dictation tools should feel immediate

The philosophy is:

> Capture speech quickly.
> Transcribe accurately.
> Deliver text immediately.
