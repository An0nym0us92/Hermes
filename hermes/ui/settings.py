from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QStackedWidget
)

from hermes.ui.components.sidebar import Sidebar

from hermes.ui.pages.home_page import HomePage
from hermes.ui.pages.config_page import ConfigPage
from hermes.ui.pages.sound_page import SoundPage
from hermes.ui.pages.history_page import HistoryPage


class SettingsWindow(QWidget):

    def __init__(self, config, engine):
        super().__init__()

        self.config = config
        self.engine = engine

        self.setWindowTitle("Hermes Settings")
        self.setFixedSize(900, 600)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # ==============================
        # SIDEBAR
        # ==============================

        self.sidebar = Sidebar()
        main_layout.addWidget(self.sidebar)

        # ==============================
        # RIGHT SIDE CONTAINER
        # ==============================

        right_container = QWidget()
        right_layout = QVBoxLayout(right_container)

        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(0)

        # ==============================
        # PAGE STACK
        # ==============================

        self.stack = QStackedWidget()

        self.home_page = HomePage(self.engine)
        self.config_page = ConfigPage(self.config)
        self.sound_page = SoundPage(self.config)
        self.history_page = HistoryPage(self.engine.history)

        self.stack.addWidget(self.home_page)
        self.stack.addWidget(self.config_page)
        self.stack.addWidget(self.sound_page)
        self.stack.addWidget(self.history_page)

        right_layout.addWidget(self.stack)

        main_layout.addWidget(right_container)

        # ==============================
        # NAVIGATION
        # ==============================

        self.sidebar.home_btn.clicked.connect(self.show_home)
        self.sidebar.config_btn.clicked.connect(self.show_config)
        self.sidebar.sound_btn.clicked.connect(self.show_sound)
        self.sidebar.history_btn.clicked.connect(self.show_history)

        # ==============================
        # ENGINE STATUS LISTENER
        # ==============================

        self.engine.add_state_listener(self.update_status)

        # default page
        self.show_home()

    # --------------------------------------------------

    def set_active_button(self, active_button):

        buttons = [
            self.sidebar.home_btn,
            self.sidebar.config_btn,
            self.sidebar.sound_btn,
            self.sidebar.history_btn
        ]

        for btn in buttons:

            if btn == active_button:
                btn.setObjectName("SidebarButtonActive")
            else:
                btn.setObjectName("SidebarButton")

            btn.style().unpolish(btn)
            btn.style().polish(btn)

    # --------------------------------------------------

    def show_home(self):

        self.stack.setCurrentWidget(self.home_page)
        self.set_active_button(self.sidebar.home_btn)

        self.home_page.refresh()

    # --------------------------------------------------

    def show_config(self):

        self.stack.setCurrentWidget(self.config_page)
        self.set_active_button(self.sidebar.config_btn)

    # --------------------------------------------------

    def show_sound(self):

        self.stack.setCurrentWidget(self.sound_page)
        self.set_active_button(self.sidebar.sound_btn)

    # --------------------------------------------------

    def show_history(self):

        self.stack.setCurrentWidget(self.history_page)
        self.set_active_button(self.sidebar.history_btn)

        self.history_page.refresh()

    # --------------------------------------------------

    def update_status(self, state):

        if state == "IDLE":
            self.sidebar.set_status("ACTIVE")

        elif state == "RECORDING":
            self.sidebar.set_status("RECORDING")

        elif state == "PROCESSING":
            self.sidebar.set_status("PROCESSING")

    # --------------------------------------------------

    def closeEvent(self, event):

        event.ignore()
        self.hide()