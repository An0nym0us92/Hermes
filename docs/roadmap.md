# Hermes Roadmap

## v0.1 – Core Engine + Modern UI (Windows Only)

ENGINE
- [x] Whisper model preload at startup
- [x] Sequential transcription queue
- [x] Manual stop only
- [x] Auto-copy + auto-paste
- [x] Basic sentence cleanup
- [x] Graceful shutdown handling
- [x] Config loader (JSON-based)
- [x] Hardened audio stream lifecycle (prevent mic lock)

UI – Foundation (PySide6)
- [x] System tray integration
- [x] Single-instance settings window
- [x] Settings window remembers last position
- [x] Tray left-click opens settings
- [x] Tray right-click context menu
- [ ] Multi-resolution tray icon (.ico: 16x16, 32x32, 48x48)

UI – Pill Overlay
- [ ] Frameless always-on-top capsule window (180x48)
- [ ] Fully rounded capsule (height/2 radius)
- [ ] Bottom-center first launch positioning
- [ ] Drag-to-move + position persistence
- [ ] Fade-in on recording start
- [ ] Fade-out when engine returns to IDLE
- [ ] Constant glow during recording
- [ ] Slower pulsing glow during processing
- [ ] Waveform reacts to microphone loudness only
- [ ] Click pill to toggle recording

SOUND
- [x] Basic start/stop/done/error sounds
- [ ] Refine subtle sci-fi sound theme
- [ ] Sound toggle (enabled/silent)
- [ ] User sound theme support
- [ ] Volume control

---

## v0.2 – Stability & Customization

- [ ] Config validation layer
- [ ] Hotkey configurable via config
- [ ] Microphone selection support
- [ ] Minimal debug logging
- [ ] Non-destructive repetition suppression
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
- [ ] Cross-platform support
- [ ] Local API endpoint
- [ ] CLI mode
- [ ] Persistent transcription history
- [ ] Docker container support
- [ ] Plugin architecture

---

## Identity

Hermes is a lightweight voice infrastructure daemon.
Clipboard-first.
Invisible until needed.
Minimal, modern, deterministic.