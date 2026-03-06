# Hermes – Project Roadmap & Product Specification

---

# Product Roadmap

---

## ✅ v0.1 — Prototype Foundation *(Completed)*

**Status:** ✔ Fully Complete
**State:** Stable Prototype Achieved

### Engine

* [x] Whisper preload at startup
* [x] Sequential transcription model
* [x] Manual stop control
* [x] Clipboard auto-copy
* [x] Retry-on-failure logic
* [x] Graceful shutdown handling

### Audio

* [x] 16kHz mono capture
* [x] FFT analysis (7 internal bands, 5 visible)
* [x] Per-frame scaling
* [x] Stable `InputStream` lifecycle

### UI

* [x] Frameless floating pill
* [x] Fade in/out lifecycle
* [x] Drag + position persistence
* [x] 5-band frequency visualizer
* [x] Dynamic glow animation
* [x] Dracula theme

### System

* [x] System tray integration
* [x] Global hotkey toggle
* [x] Audio feedback (start / stop / done / error)

---

## 🚧 v1.0 — Stable Daily Driver *(Current Phase)*

**Status:** In Progress
**Goal:** Freeze architecture and ship a stable daily-use tool.
**Policy:** No feature creep.

### UI Polish

* [x] Hermes logo integration
* [x] Compact 125px pill layout
* [x] Recording radiance effect
* [x] Premium processing animation
* [x] Spacing refinement

### Tray

* [ ] Multi-resolution `.ico` packaging verification

### Settings

* [ ] Clean layout pass
* [ ] Remove unused options
* [ ] Improve structure clarity

### Engine Quality

* [ ] Optional microphone selection
* [ ] Basic logging toggle
* [ ] Minor error-message polish

---

## 🔧 v1.1 — Stability & Usability

**Status:** Planned
**Scope:** Refinement only *(no new features)*

* [ ] Micro performance improvements
* [ ] Memory footprint verification
* [ ] Edge-case audio handling
* [ ] Minor UX refinements
* [ ] Error reporting cleanup

---

## 🚀 v2.0 — Personal Power Features

**Status:** Future Expansion
**Scope:** Enhancement, not a core rewrite

* [ ] Configurable hotkey
* [ ] History panel improvements
* [ ] Long recording chunk handling
* [ ] Optional light theme
* [ ] Enhanced configuration UI
* [ ] Lightweight performance monitor

---

## 🏗 v3.0 — Platform Evolution

**Status:** Long-Term Vision
**Scope:** Architectural expansion

* [ ] Background Windows service mode
* [ ] Auto-start on login
* [ ] Local API endpoint
* [ ] Plugin system
* [ ] Multi-model support
* [ ] Cross-platform support
* [ ] Docker packaging
* [ ] Optional cloud sync

---

# Structural Improvements Introduced

This roadmap now includes:

* Clear completion markers
* Explicit phase status labels
* Checkbox tracking for progress visibility
* Goals defined per phase
* Removal of ambiguity in project direction

A quick glance now reveals the development state:

* **v0.1** → Complete
* **v1.0** → Active
* **v1.1** → Hardening phase
* **v2.0** → Feature expansion
* **v3.0** → Long-term evolution

---

# Home Page Metrics (Final Design)

The Home page contains **two sections of statistics**.

These are intentionally simple and derived from real data only.

---

## Session Statistics

Metrics reset whenever Hermes restarts.

Displayed values:

* Recordings this session
* Words this session
* Average WPM (session)
* Total speaking time (session)

These are calculated from runtime counters inside the engine.

---

## Today Statistics

Metrics derived from `history.json`.

Displayed values:

* Recordings today
* Words today
* Average WPM today
* Total speaking time today

Implementation strategy:

```
Filter history.json entries by timestamp → current date
Aggregate metrics
```

Advantages:

* Cheap to compute
* Reliable
* Fully local
* No artificial analytics

---

# Settings Sidebar Structure (Final Lock)

The settings sidebar contains only four sections:

* **Home**
* **Configuration**
* **Sound**
* **History**

There is **no separate Statistics tab**.

Statistics live directly inside **Home**.

---

# Configuration Page (Final Scope)

The configuration page contains only essential controls.

## Recording

* Microphone dropdown
* Push-to-talk toggle
* Hotkey display *(editable later)*
* History limit dropdown

  * 10
  * 20
  * 50

## Application

* Launch at startup
* Enable logging

No cosmetic toggles.
No unnecessary UI options.

---

# Sound Page

Controls system audio feedback.

## Options

* Enable sounds *(master toggle)*
* Start sound toggle
* Stop sound toggle
* Done sound toggle
* Error sound toggle

These flags are stored in:

```
config.json
```

Sound playback behavior:

```
play_sound(event, config)
```

The `play_sound()` function checks configuration flags before playing any sound.

---

# History Page

The history interface displays past transcripts.

## History List

Each entry shows:

* Timestamp
* Text preview

Interaction behavior:

* Clicking an item copies text
* Selecting an item loads it into the preview editor

## Controls

* Copy edited text
* Clear history

## Additional Settings

* History size dropdown

## Performance Strategy

History entries are **loaded lazily** to avoid unnecessary UI overhead.

---

# Design Philosophy

Hermes intentionally avoids unnecessary complexity.

Principles:

* Local-first processing
* Minimal UI
* Real metrics instead of fake analytics
* Fast interaction loop
* Stable architecture before feature expansion

Hermes is designed to behave like a **system utility**, not a large application.



fucked requirements.txt regenerate iit