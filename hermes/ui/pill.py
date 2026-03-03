from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, QPropertyAnimation
from PySide6.QtGui import QPainter, QColor


class HermesPill(QWidget):
    def __init__(self, engine, config):
        super().__init__()

        self.engine = engine
        self.config = config
        self.state = "IDLE"

        # Slightly larger to allow glow breathing space
        self.setFixedSize(150, 50)

        self.setWindowFlag(Qt.FramelessWindowHint)
        self.setWindowFlag(Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Fade animation
        self.setWindowOpacity(1.0)
        self.fade_anim = QPropertyAnimation(self, b"windowOpacity")
        self.fade_anim.setDuration(350)
        self.fade_anim.finished.connect(self._on_fade_finished)
        self._fading_out = False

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
    # Drag + Click Logic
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
    # Fade Logic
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
    # Paint (Manual Glow)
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

        # ---- Glow Layer ----
        if self.state in ("RECORDING", "PROCESSING"):
            base_alpha = 90 if self.state == "RECORDING" else 60

            for i in range(3):
                glow_color = QColor("#6a13ec")
                glow_color.setAlpha(base_alpha - i * 20)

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