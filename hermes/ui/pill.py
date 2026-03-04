from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, QPropertyAnimation, QTimer
from PySide6.QtGui import QPainter, QColor, QIcon, QPixmap
from pathlib import Path
import math
import time


class HermesPill(QWidget):
    def __init__(self, engine, config):
        super().__init__()

        self.engine = engine
        self.config = config
        self.state = "IDLE"

        self.setFixedSize(125, 54)

        self.setWindowFlag(Qt.FramelessWindowHint)
        self.setWindowFlag(Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Load logo
        icon_path = Path(__file__).resolve().parent.parent.parent / "assets" / "icons" / "hermes.ico"
        self.logo_icon = QIcon(str(icon_path))

        # Animation timing
        self.start_time = time.time()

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
        self.start_time = time.time()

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

        # Time-based pulse
        t = time.time() - self.start_time
        pulse = (math.sin(t * 3) + 1) / 2  # 0 → 1

        # ---- Glow ----
        if self.state in ("RECORDING", "PROCESSING"):

            if self.state == "RECORDING":
                level = self.engine.recorder.get_level()
                strength = min(level * 60.0, 1.0)
                base_alpha = 40 + int(130 * strength)
            else:
                base_alpha = 60 + int(40 * pulse)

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

        # ---- Capsule ----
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

        # ---- RECORDING MODE ----
        if self.state == "RECORDING":

            logo_size = 22
            logo_y = height / 2 - logo_size / 2
            logo_x = margin + 7

            # ---- Enhanced White Radiance (Recording Only) ----
            level = self.engine.recorder.get_level()

            # Base breathing even when silent
            t = time.time() - self.start_time
            base_pulse = (math.sin(t * 3.0) + 1) / 2  # 0 → 1

            # Voice energy
            voice_energy = min(level * 10.0, 1.0)

            # Combine both (voice dominates)
            combined = max(voice_energy, base_pulse * 0.4)

            # Non-linear curve for stronger visual response
            combined = combined ** 1.5

            radiance_alpha = 25 + int(120 * combined)

            radiance_color = QColor("#ffffff")
            radiance_color.setAlpha(radiance_alpha)

            painter.setBrush(radiance_color)
            painter.setPen(Qt.NoPen)

            radiance_size = logo_size + 10 + int(4 * combined)

            radiance_x = logo_x + logo_size / 2 - radiance_size / 2
            radiance_y = logo_y + logo_size / 2 - radiance_size / 2

            painter.drawEllipse(
                radiance_x,
                radiance_y,
                radiance_size,
                radiance_size
            )

            # Draw Logo
            pixmap = self.logo_icon.pixmap(logo_size, logo_size)
            painter.drawPixmap(int(logo_x), int(logo_y), pixmap)

            # Bars
            bands = self.engine.recorder.get_bands()
            active_bands = bands[:5]

            bar_count = 5
            bar_width = 5
            spacing = 6

            bar_area_start = logo_x + logo_size + 10
            bar_area_width = width - bar_area_start - margin - 6

            total_width = bar_count * bar_width + (bar_count - 1) * spacing
            start_x = bar_area_start + (bar_area_width - total_width) / 2
            center_y = height / 2
            max_bar_height = rect_height * 0.7

            painter.setBrush(QColor("#ffffff"))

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

        # ---- PROCESSING MODE ----
        elif self.state == "PROCESSING":

            t = time.time() - self.start_time
            pulse = (math.sin(t * 2.4) + 1) / 2
            pulse = pulse ** 1.8

            logo_size = 24
            logo_x = width / 2 - logo_size / 2
            logo_y = height / 2 - logo_size / 2

            # Ambient Glow
            ambient_alpha = 30 + int(110 * pulse)
            ambient_color = QColor("#6a13ec")
            ambient_color.setAlpha(ambient_alpha)

            painter.setBrush(ambient_color)
            painter.setPen(Qt.NoPen)

            ambient_size = logo_size + 10
            ambient_x = width / 2 - ambient_size / 2
            ambient_y = height / 2 - ambient_size / 2

            painter.drawEllipse(
                ambient_x,
                ambient_y,
                ambient_size,
                ambient_size
            )

            # Logo
            painter.setOpacity(0.85 + 0.15 * pulse)
            pixmap = self.logo_icon.pixmap(logo_size, logo_size)
            painter.drawPixmap(int(logo_x), int(logo_y), pixmap)
            painter.setOpacity(1.0)

            # Beams
            beam_height = 2
            beam_color = QColor("#bd93f9")
            beam_color.setAlpha(120 + int(80 * pulse))

            painter.setBrush(beam_color)
            painter.setPen(Qt.NoPen)

            center_x = width / 2
            center_y = height / 2

            gap = 20
            max_length = (rect_width / 2) - gap - 8
            beam_length = max_length * (0.6 + 0.4 * pulse)

            painter.drawRoundedRect(
                center_x - gap - beam_length,
                center_y - beam_height / 2,
                beam_length,
                beam_height,
                1,
                1
            )

            painter.drawRoundedRect(
                center_x + gap,
                center_y - beam_height / 2,
                beam_length,
                beam_height,
                1,
                1
            )