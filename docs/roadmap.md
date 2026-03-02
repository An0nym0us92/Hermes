# Hermes Roadmap

## v0.1 – Core Engine + Minimal Modern UI (Windows Only)

ENGINE
- [ ] Whisper model preload at startup
- [ ] Sequential transcription queue
- [ ] Manual stop only
- [ ] Auto-copy + auto-paste
- [ ] Basic sentence cleanup
- [ ] Retry-on-failure (1 retry)
- [ ] Graceful shutdown handling
- [ ] Config loader (JSON-based)

UI (PySide6)
- [ ] System tray integration
- [ ] Fixed modern dark settings panel
- [ ] Frameless mini pill window
- [ ] Pill appears only on recording or manual tray action
- [ ] Pill remembers last position
- [ ] Pulsing glow animation during processing
- [ ] Amplitude-based visualizer during recording
- [ ] 5-second fade-out animation
- [ ] Dark theme styling

SOUND
- [ ] Subtle sci-fi sound system
- [ ] Sound toggle (enabled/silent)
- [ ] User sound theme support
- [ ] Volume control

---

## v0.2 – Stability & Customization

- [ ] Config validation layer
- [ ] Hotkey configurable via config
- [ ] Microphone selection support
- [ ] Minimal debug logging
- [ ] Heuristic filler-word cleanup
- [ ] Volume normalization option
- [ ] Long-recording chunked transcription
- [ ] Performance monitoring utility
- [ ] Light theme option
- [ ] Pill position configuration UI

---

## v0.3 – Background Service Mode

- [ ] True background daemon architecture
- [ ] Auto-start with Windows
- [ ] Silent background mode
- [ ] Resource watchdog system

---

## v0.4 – Advanced Capabilities

- [ ] Streaming (live) transcription mode
- [ ] Cross-platform support (Linux/macOS)
- [ ] Local API endpoint
- [ ] CLI mode
- [ ] Persistent transcription history
- [ ] Docker container support
- [ ] Plugin architecture

---

## Long-Term Vision

Hermes evolves into a lightweight local voice infrastructure layer with modular AI integration.