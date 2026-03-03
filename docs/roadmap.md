# Hermes Roadmap

## v0.1 – Core Engine + Minimal Modern UI (Windows Only)

ENGINE
- [x] Whisper model preload at startup
- [x] Sequential transcription queue
- [x] Manual stop only
- [x] Auto-copy + auto-paste
- [x] Basic sentence cleanup
- [x] Graceful shutdown handling
- [x] Config loader (JSON-based)

UI (PySide6)
- [x] System tray integration
- [ ] Multi-resolution tray icon (.ico: 16x16, 32x32, 48x48)
- [ ] Fixed modern dark settings panel (single instance)
- [ ] Settings window remembers last position
- [ ] Tray left-click opens settings
- [ ] Tray right-click opens context menu
- [ ] Frameless mini pill window
- [ ] Pill appears only on recording or manual tray action
- [ ] Pill remembers last position
- [ ] Pulsing glow animation during processing
- [ ] Amplitude-based visualizer during recording
- [ ] 5-second fade-out animation
- [ ] Dark theme styling (v0.1 only)

SOUND
- [x] Basic sound feedback (start/stop/done/error)
- [ ] Subtle sci-fi sound theme refinement
- [ ] Sound toggle (enabled/silent)
- [ ] User sound theme support
- [ ] Volume control

---

## v0.2 – Stability & Customization

- [ ] Config validation layer
- [ ] Hotkey configurable via config
- [ ] Microphone selection support
- [ ] Minimal debug logging
- [ ] Heuristic filler-word cleanup (non-destructive)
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

## Identity Notes

- Hermes is a lightweight voice infrastructure daemon.
- Clipboard-first workflow.
- Invisible until needed.
- Designed for AI interaction and messaging efficiency.