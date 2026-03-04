Good. The content is solid. The problem isn’t scope — it’s visibility. Right now it reads like notes. We’ll turn it into a **clear status dashboard** without removing anything.

Nothing deleted. Just structured.

Here is the polished, Markdown-ready version:

---

# Hermes Roadmap

---

## ✅ v0.1 – Prototype Foundation (Completed)

**Status:** ✔ Fully Complete
**State:** Stable Prototype Achieved

### ENGINE

* [x] Whisper preload at startup
* [x] Sequential transcription model
* [x] Manual stop control
* [x] Clipboard auto-copy
* [x] Retry-on-failure logic
* [x] Graceful shutdown handling

### AUDIO

* [x] 16kHz mono capture
* [x] FFT analysis (7 internal bands, 5 visible)
* [x] Per-frame scaling
* [x] Stable InputStream lifecycle

### UI

* [x] Frameless floating pill
* [x] Fade in/out lifecycle
* [x] Drag + position persistence
* [x] 5-band frequency visualizer
* [x] Dynamic glow
* [x] Dracula theme only

### SYSTEM

* [x] System tray integration
* [x] Global hotkey toggle
* [x] Audio feedback (start / stop / done / error)

---

## 🚧 v1.0 – Stable Daily Driver (Current Phase)

**Status:** In Progress
**Goal:** Freeze architecture. Ship stable daily driver. No feature creep.

### UI POLISH

* [x] Hermes logo integration
* [x] Compact 125px pill layout
* [x] Recording radiance
* [x] Premium processing animation
* [x] Spacing refinement

### TRAY

* [ ] Multi-resolution `.ico` packaging verification

### SETTINGS

* [ ] Clean layout pass
* [ ] Remove unused options
* [ ] Improve structure clarity

### ENGINE QUALITY

* [ ] Optional mic selection
* [ ] Basic logging toggle
* [ ] Minor error messaging polish

---

## 🔧 v1.1 – Stability & Usability

**Status:** Planned
**Scope:** Refinement only (No new features)

* [ ] Micro performance improvements
* [ ] Memory footprint check
* [ ] Edge-case audio handling
* [ ] Minor UX refinements
* [ ] Error reporting cleanup

---

## 🚀 v2.0 – Personal Power Features

**Status:** Future Expansion
**Scope:** Enhancement, not core rewrite

* [ ] Configurable hotkey
* [ ] History panel
* [ ] Long recording chunk handling
* [ ] Optional light theme
* [ ] Enhanced configuration UI
* [ ] Lightweight performance monitor

---

## 🏗 v3.0 – Platform Evolution

**Status:** Long-Term Vision
**Scope:** Architectural Expansion

* [ ] Background Windows service mode
* [ ] Auto-start on login
* [ ] Local API endpoint
* [ ] Plugin system
* [ ] Multi-model support
* [ ] Cross-platform support
* [ ] Docker packaging
* [ ] Optional cloud sync

---

# What Changed (Structurally)

* Clear completion markers
* Explicit phase status labels
* Checkboxes for visibility
* Goals stated per phase
* Emotional ambiguity removed

Now you can glance at this and instantly know:

* v0.1 = done
* v1.0 = active
* v1.1 = hardening
* v2.0 = enhancement
* v3.0 = evolution

That’s how roadmaps should read.





On Home page:

Session

Recordings this session

Words this session

Average WPM (session)

Total speaking time (session)

Today

Recordings today

Words today

Average WPM today

Total speaking time today

We can compute Today from history.json by filtering timestamps.

Cheap.
Reliable.
Real.

No fake analytics.

⚙ Settings Sidebar Structure (Final Lock)

Sidebar:

Home

Configuration

Sound

History

No Statistics tab.
Stats live in Home.

⚙ Configuration Page (Final Scope)

Recording:

Microphone dropdown

Push-to-talk toggle

Toggle hotkey display (editable later)

History limit dropdown (10 / 20 / 50)

Application:

Launch at startup

Enable logging

That’s it.

No fake toggles.
No appearance junk.

🔊 Sound Page

Enable sounds (master)

Start sound toggle

Stop sound toggle

Done sound toggle

Error sound toggle

Flags stored in config.json.

play_sound() 

sound

 will check config before playing.

📜 History Page

Scroll list:

Timestamp

Text preview

Copy on click

Clear history

History size dropdown

Loaded lazily.