# hermes/ui/settings.py

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel,
    QStackedWidget, QComboBox, QSlider, QSpinBox,
    QListWidget, QListWidgetItem, QLineEdit, QTextEdit,
    QMessageBox, QMenu, QCheckBox
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QGuiApplication
import sounddevice as sd


class SettingsWindow(QWidget):
    def __init__(self, config, engine):
        super().__init__()

        self.config = config
        self.engine = engine

        self.setWindowTitle("Hermes Settings")
        self.setFixedSize(900, 600)

        self._initial_model = self.config.get("model_size")
        self._initial_compute = self.config.get("compute_type")
        self._initial_beam = self.config.get("beam_size")

        self._build_ui()
        self._restore_position()

        # Live home stats update
        self.stats_timer = QTimer(self)
        self.stats_timer.timeout.connect(self._update_home_stats)
        self.stats_timer.start(1000)

        self.engine.add_state_listener(self._engine_state_changed)

    # =====================================================
    # UI STRUCTURE
    # =====================================================

    def _build_ui(self):
        main = QHBoxLayout(self)
        main.setContentsMargins(15, 15, 15, 15)
        main.setSpacing(15)

        sidebar = QVBoxLayout()
        sidebar.setSpacing(10)

        self.stack = QStackedWidget()

        btn_home = QPushButton("Home")
        btn_config = QPushButton("Configuration")
        btn_sound = QPushButton("Sound")
        btn_history = QPushButton("History")

        sidebar.addWidget(btn_home)
        sidebar.addWidget(btn_config)
        sidebar.addWidget(btn_sound)
        sidebar.addWidget(btn_history)
        sidebar.addStretch()

        main.addLayout(sidebar)
        main.addWidget(self.stack)

        self.stack.addWidget(self._home_page())
        self.stack.addWidget(self._config_page())
        self.stack.addWidget(self._sound_page())
        self.stack.addWidget(self._history_page())

        btn_home.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        btn_config.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        btn_sound.clicked.connect(lambda: self.stack.setCurrentIndex(2))
        btn_history.clicked.connect(lambda: self.stack.setCurrentIndex(3))

    # =====================================================
    # HOME PAGE
    # =====================================================

    def _home_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(10)

        self.home_words_today = QLabel()
        self.home_recordings_today = QLabel()
        self.home_session_words = QLabel()
        self.home_avg_wpm = QLabel()

        layout.addWidget(self.home_words_today)
        layout.addWidget(self.home_recordings_today)
        layout.addWidget(self.home_session_words)
        layout.addWidget(self.home_avg_wpm)

        layout.addStretch()
        self._update_home_stats()

        return page

    def _update_home_stats(self):
        today = self.engine.get_today_stats()
        session = self.engine.get_session_stats()

        self.home_words_today.setText(f"Words Today: {today['words']}")
        self.home_recordings_today.setText(f"Recordings Today: {today['recordings']}")
        self.home_session_words.setText(f"Session Words: {session['words']}")
        self.home_avg_wpm.setText(f"Average WPM: {session['avg_wpm']}")

    # =====================================================
    # CONFIGURATION PAGE
    # =====================================================

    def _config_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        # Microphone
        layout.addWidget(QLabel("Microphone"))
        self.mic_combo = QComboBox()
        self._load_mics()
        layout.addWidget(self.mic_combo)

        # Model Size
        layout.addWidget(QLabel("Model Size"))
        self.model_combo = QComboBox()
        self.model_combo.addItems(["tiny", "base", "small", "medium", "large"])
        self.model_combo.setCurrentText(self.config.get("model_size", "small"))
        layout.addWidget(self.model_combo)

        # Compute Type
        layout.addWidget(QLabel("Compute Type"))
        self.compute_combo = QComboBox()
        self.compute_combo.addItems(["int8", "int16", "float32"])
        self.compute_combo.setCurrentText(self.config.get("compute_type", "int8"))
        layout.addWidget(self.compute_combo)

        # Beam Size
        layout.addWidget(QLabel("Beam Size"))
        self.beam_slider = QSlider(Qt.Horizontal)
        self.beam_slider.setMinimum(1)
        self.beam_slider.setMaximum(5)
        self.beam_slider.setValue(self.config.get("beam_size", 3))
        layout.addWidget(self.beam_slider)

        # Keep last N transcripts inline
        row = QHBoxLayout()
        row.setSpacing(10)
        row.setContentsMargins(0, 8, 0, 8)

        row.addWidget(QLabel("Keep last"))

        self.history_spin = QSpinBox()
        self.history_spin.setMinimum(1)
        self.history_spin.setMaximum(500)
        self.history_spin.setValue(self.config.get("history_limit", 20))
        self.history_spin.setMinimumWidth(90)
        self.history_spin.setMaximumWidth(110)

        row.addWidget(self.history_spin)
        row.addWidget(QLabel("transcripts"))
        row.addStretch()

        layout.addLayout(row)
        layout.addSpacing(20)
        layout.addStretch()

        # Signals
        self.model_combo.currentTextChanged.connect(self._save_config)
        self.compute_combo.currentTextChanged.connect(self._save_config)
        self.beam_slider.valueChanged.connect(self._save_config)
        self.history_spin.valueChanged.connect(self._save_config)
        self.mic_combo.currentTextChanged.connect(self._save_config)

        return page

    def _load_mics(self):
        devices = sd.query_devices()
        inputs = [d["name"] for d in devices if d["max_input_channels"] > 0]
        self.mic_combo.addItems(inputs)

        selected = self.config.get("selected_mic")
        if selected and selected in inputs:
            self.mic_combo.setCurrentText(selected)

    # =====================================================
    # SOUND PAGE (placeholder stable)
    # =====================================================

    def _sound_page(self):
        from hermes.sound import play_sound

        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(10)

        self.master = QCheckBox("Enable Sound")
        self.master.setChecked(self.config.get("sound_enabled", True))
        layout.addWidget(self.master)

        self.boot = QCheckBox("Boot Sound")
        self.boot.setChecked(self.config.get("sound_boot", True))
        layout.addWidget(self.boot)

        self.start = QCheckBox("Start Sound")
        self.start.setChecked(self.config.get("sound_start", True))
        layout.addWidget(self.start)

        self.stop = QCheckBox("Stop Sound")
        self.stop.setChecked(self.config.get("sound_stop", True))
        layout.addWidget(self.stop)

        self.done = QCheckBox("Done Sound")
        self.done.setChecked(self.config.get("sound_done", True))
        layout.addWidget(self.done)

        self.error = QCheckBox("Error Sound")
        self.error.setChecked(self.config.get("sound_error", True))
        layout.addWidget(self.error)

        preview_row = QHBoxLayout()
        preview_row.addWidget(QPushButton("Preview Boot", clicked=lambda: play_sound("boot", self.config)))
        preview_row.addWidget(QPushButton("Preview Start", clicked=lambda: play_sound("start", self.config)))
        preview_row.addWidget(QPushButton("Preview Stop", clicked=lambda: play_sound("stop", self.config)))
        preview_row.addWidget(QPushButton("Preview Done", clicked=lambda: play_sound("done", self.config)))
        preview_row.addWidget(QPushButton("Preview Error", clicked=lambda: play_sound("error", self.config)))

        layout.addLayout(preview_row)
        layout.addStretch()

        self.master.stateChanged.connect(self._handle_master_toggle)
        self.start.stateChanged.connect(self._save_config)
        self.stop.stateChanged.connect(self._save_config)
        self.done.stateChanged.connect(self._save_config)
        self.error.stateChanged.connect(self._save_config)

        return page

    def _handle_master_toggle(self):
        enabled = self.master.isChecked()

        # master controls start/stop/done only
        self.start.setChecked(enabled)
        self.stop.setChecked(enabled)
        self.done.setChecked(enabled)

        self._save_config()

    # =====================================================
    # HISTORY PAGE
    # =====================================================

    def _history_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(10)

        self.history_search = QLineEdit()
        self.history_search.setPlaceholderText("Search history...")
        layout.addWidget(self.history_search)

        self.history_list = QListWidget()
        self.history_list.setWordWrap(True)
        self.history_list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.history_list.setSpacing(8)
        layout.addWidget(self.history_list)

        self.history_editor = QTextEdit()
        self.history_editor.setPlaceholderText("Select transcript to preview/edit...")
        layout.addWidget(self.history_editor)

        btn_row = QHBoxLayout()

        copy_btn = QPushButton("Copy Edited Text")
        copy_btn.clicked.connect(self._copy_editor_text)
        btn_row.addWidget(copy_btn)

        clear_btn = QPushButton("Clear History")
        clear_btn.clicked.connect(self._clear_history)
        btn_row.addWidget(clear_btn)

        layout.addLayout(btn_row)

        self.history_search.textChanged.connect(self._filter_history)
        self.history_list.itemClicked.connect(self._load_selected_history)
        self.history_list.setContextMenuPolicy(Qt.CustomContextMenu)
        self.history_list.customContextMenuRequested.connect(self._history_context_menu)

        self._refresh_history()

        return page


    def _refresh_history(self):
        self.history_list.clear()
        self._history_cache = list(reversed(self.engine.history.get_all()))

        for entry in self._history_cache:
            preview = entry["text"][:120]
            item = QListWidgetItem(f"{entry['timestamp']}\n{preview}")
            self.history_list.addItem(item)


    def _filter_history(self, text):
        for i in range(self.history_list.count()):
            item = self.history_list.item(i)
            item.setHidden(text.lower() not in item.text().lower())


    def _load_selected_history(self, item):
        index = self.history_list.row(item)
        entry = self._history_cache[index]
        self.history_editor.setPlainText(entry["text"])


    def _copy_editor_text(self):
        QGuiApplication.clipboard().setText(self.history_editor.toPlainText())


    def _history_context_menu(self, position):
        item = self.history_list.itemAt(position)
        if not item:
            return

        menu = QMenu()
        copy_action = menu.addAction("Copy")
        delete_action = menu.addAction("Delete")

        action = menu.exec(self.history_list.mapToGlobal(position))

        if action == copy_action:
            QGuiApplication.clipboard().setText(item.text())

        elif action == delete_action:
            index = self.history_list.row(item)
            real_index = len(self._history_cache) - 1 - index
            self.engine.history.delete(real_index)
            self._refresh_history()


    def _clear_history(self):
        reply = QMessageBox.question(
            self,
            "Confirm Clear History",
            "Are you sure you want to permanently delete all transcripts?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.engine.history.clear()
            self._refresh_history()

    # =====================================================
    # ENGINE LISTENER
    # =====================================================

    def _engine_state_changed(self, state):
        if state == "IDLE":
            self._refresh_history()
            self._update_home_stats()

    # =====================================================
    # SAVE CONFIG
    # =====================================================

    def _save_config(self):
        self.config.data["model_size"] = self.model_combo.currentText()
        self.config.data["compute_type"] = self.compute_combo.currentText()
        self.config.data["beam_size"] = self.beam_slider.value()
        self.config.data["history_limit"] = self.history_spin.value()
        self.config.data["selected_mic"] = self.mic_combo.currentText()

        # SOUND FLAGS
        if hasattr(self, "master"):
            self.config.data["sound_enabled"] = self.master.isChecked()
            self.config.data["sound_boot"] = self.boot.isChecked()
            self.config.data["sound_start"] = self.start.isChecked()
            self.config.data["sound_stop"] = self.stop.isChecked()
            self.config.data["sound_done"] = self.done.isChecked()
            self.config.data["sound_error"] = self.error.isChecked()

        self.config.save()

        if (
            self.model_combo.currentText() != self._initial_model or
            self.compute_combo.currentText() != self._initial_compute or
            self.beam_slider.value() != self._initial_beam
        ):
            QMessageBox.information(
                self,
                "Restart Required",
                "Model settings will apply after restarting Hermes."
            )
            self._initial_model = self.model_combo.currentText()
            self._initial_compute = self.compute_combo.currentText()
            self._initial_beam = self.beam_slider.value()

    # =====================================================
    # POSITION
    # =====================================================

    def _restore_position(self):
        pos = self.config.get_settings_position()
        if pos:
            self.move(pos["x"], pos["y"])

    def closeEvent(self, event):
        self.config.set_settings_position({
            "x": self.x(),
            "y": self.y()
        })
        event.ignore()
        self.hide()