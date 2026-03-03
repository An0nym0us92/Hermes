from PySide6.QtWidgets import QWidget, QGraphicsDropShadowEffect
from PySide6.QtCore import Qt, QTimer, QPropertyAnimation
from PySide6.QtGui import QPainter, QColor, QBrush


class HermesPill(QWidget):
    def __init__(self, engine, config):
        super().__init__()

        self.engine = engine
        self.config = config
        self.state = "IDLE"

        self.setFixedSize(150, 50)

        self.setWindowFlag(Qt.FramelessWindowHint)
        self.setWindowFlag(Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Glow setup here
        self.glow = QGraphicsDropShadowEffect(self)
        self.glow.setBlurRadius(15)
        self.glow.setColor(QColor("#6a13ec"))
        self.glow.setOffset(0)
        self.setGraphicsEffect(self.glow)
        self.glow.setEnabled(False)

        # Fade animation setup
        self.setWindowOpacity(1.0)

        self.fade_anim = QPropertyAnimation(self, b"windowOpacity")
        self.fade_anim.setDuration(350)
        self.fade_anim.finished.connect(self._on_fade_finished)

        self._fading_out = False

        self.hide()


    def _on_fade_finished(self):
        if self._fading_out:
            self.hide()
            self.setWindowOpacity(1.0)  # reset safely
            self._fading_out = False
            
    def on_state_change(self, state):
        self.state = state

        if state in ("RECORDING", "PROCESSING"):
            if not self.isVisible():
                self._position_initial()
                self.show()
                self._fade_in()

        elif state == "IDLE":
            self._fade_out()

        self.update()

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
                # Save position immediately after drag
                self._save_position()
            else:
                self.engine.toggle_recording()

            self._dragging = False

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        bg_color = QColor("#1a1b26")
        painter.setBrush(QBrush(bg_color))
        painter.setPen(Qt.NoPen)

        radius = self.height() / 2
        margin = 5
        rect_width = self.width() - margin * 2
        rect_height = self.height() - margin * 2

        painter.drawRoundedRect(
            margin,
            margin,
            rect_width,
            rect_height,
            rect_height / 2,
            rect_height / 2
        )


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