from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, QPropertyAnimation, QTimer
from PySide6.QtGui import QPainter, QColor


class HermesPill(QWidget):
    def __init__(self, engine, config):
        super().__init__()

        self.engine = engine
        self.config = config
        self.state = "IDLE"

        self.setFixedSize(170, 54)

        self.setWindowFlag(Qt.FramelessWindowHint)
        self.setWindowFlag(Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Fade animation
        self.setWindowOpacity(1.0)
        self.fade_anim = QPropertyAnimation(self, b"windowOpacity")
        self.fade_anim.setDuration(350)
        self.fade_anim.finished.connect(self._on_fade_finished)
        self._fading_out = False

        # Visual update timer
        self.wave_timer = QTimer(self)
        self.wave_timer.timeout.connect(self.update)
        self.wave_timer.start(30)

        self.hide()

    # -----------------------
    # State Handling
    # -----------------------

    def on_state_change(self, state):
        self.state = state

        if state in ("RECORDING", "PROCESSING"):
            if not self.isVisible():
                self._position_initial()
                self._fade_in()

        elif state == "IDLE":
            self._fade_out()

        self.update()

    # -----------------------
    # Position Logic
    # -----------------------

    def _position_initial(self):
        pos = self.config.data.get("ui", {}).get("pill_position")

        if pos:
            self.move(pos["x"], pos["y"])
        else:
            screen = self.screen().geometry()
            x = screen.center().x() - self.width() // 2
            y = screen.bottom() - self.height() - 80
            self.move(x, y)

    def _save_position(self):
        if "ui" not in self.config.data:
            self.config.data["ui"] = {}

        self.config.data["ui"]["pill_position"] = {
            "x": self.x(),
            "y": self.y()
        }

        self.config.save()

    # -----------------------
    # Drag + Click
    # -----------------------

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._drag_start_pos = event.globalPosition().toPoint()
            self._window_start_pos = self.pos()
            self._dragging = False

    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton:
            delta = event.globalPosition().toPoint() - self._drag_start_pos
            self.move(self._window_start_pos + delta)
            self._dragging = True

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            if getattr(self, "_dragging", False):
                self._save_position()
            else:
                self.engine.toggle_recording()

            self._dragging = False

    # -----------------------
    # Fade
    # -----------------------

    def _fade_in(self):
        self.fade_anim.stop()
        self._fading_out = False

        self.setWindowOpacity(0.0)
        self.show()

        self.fade_anim.setStartValue(0.0)
        self.fade_anim.setEndValue(1.0)
        self.fade_anim.start()

    def _fade_out(self):
        self.fade_anim.stop()
        self._fading_out = True

        self.fade_anim.setStartValue(self.windowOpacity())
        self.fade_anim.setEndValue(0.0)
        self.fade_anim.start()

    def _on_fade_finished(self):
        if self._fading_out:
            self.hide()
            self.setWindowOpacity(1.0)
            self._fading_out = False

    # -----------------------
    # Paint
    # -----------------------

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        width = self.width()
        height = self.height()

        margin = 10
        rect_width = width - margin * 2
        rect_height = height - margin * 2
        radius = rect_height / 2

        # ---- Get Data ----
        level = self.engine.recorder.get_level()
        bands = self.engine.recorder.get_bands()

        # ---- Dynamic Glow ----
        if self.state in ("RECORDING", "PROCESSING"):

            if self.state == "RECORDING":
                strength = min(level * 60.0, 1.0)
                base_alpha = 40 + int(130 * strength)
            else:
                base_alpha = 60

            for i in range(3):
                glow_color = QColor("#6a13ec")
                glow_color.setAlpha(max(0, base_alpha - i * 30))

                painter.setBrush(glow_color)
                painter.setPen(Qt.NoPen)

                expansion = 3 + i * 2

                painter.drawRoundedRect(
                    margin - expansion,
                    margin - expansion,
                    rect_width + expansion * 2,
                    rect_height + expansion * 2,
                    (rect_height + expansion * 2) / 2,
                    (rect_height + expansion * 2) / 2
                )

        # ---- Main Capsule ----
        bg_color = QColor("#1a1b26")
        painter.setBrush(bg_color)
        painter.setPen(Qt.NoPen)

        painter.drawRoundedRect(
            margin,
            margin,
            rect_width,
            rect_height,
            radius,
            radius
        )

        # ---- Real Frequency Bars (5 Active Bands) ----
        if self.state == "RECORDING":

            bar_count = 5
            bar_width = 5
            spacing = 7

            # Use first 5 meaningful bands
            active_bands = bands[:5]

            total_width = bar_count * bar_width + (bar_count - 1) * spacing
            start_x = self.width() / 2 - total_width / 2
            center_y = self.height() / 2
            max_bar_height = rect_height * 0.75

            painter.setBrush(QColor("#ffffff"))
            painter.setPen(Qt.NoPen)

            for i in range(bar_count):
                band_value = min(active_bands[i] * 1.8, 1.0)
                bar_height = max(4, max_bar_height * band_value)

                x = start_x + i * (bar_width + spacing)
                y = center_y - bar_height / 2

                painter.drawRoundedRect(
                    x,
                    y,
                    bar_width,
                    bar_height,
                    2,
                    2
                )