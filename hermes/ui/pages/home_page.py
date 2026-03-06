from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame
)

from hermes.ui.components.metric_card import MetricCard


class HomePage(QWidget):

    def __init__(self, engine):
        super().__init__()

        self.engine = engine

        # Listen to engine state changes
        self.engine.add_state_listener(self.on_engine_state)

        main = QVBoxLayout(self)
        main.setContentsMargins(40, 32, 40, 32)
        main.setSpacing(40)

        # ======================
        # PAGE TITLE
        # ======================

        title = QLabel("Overview")
        title.setObjectName("PageTitle")
        main.addWidget(title)

        # ======================
        # SESSION
        # ======================

        session_header = QHBoxLayout()

        session_label = QLabel("SESSION")
        session_label.setObjectName("SectionLabel")

        session_line = QFrame()
        session_line.setObjectName("SectionDivider")

        session_header.addWidget(session_label)
        session_header.addWidget(session_line)

        main.addLayout(session_header)

        session_row = QHBoxLayout()
        session_row.setSpacing(24)

        self.session_recordings = MetricCard("Recordings")
        self.session_words = MetricCard("Words")
        self.session_wpm = MetricCard("Avg. WPM")
        self.session_time = MetricCard("Time")

        session_row.addWidget(self.session_recordings, 1)
        session_row.addWidget(self.session_words, 1)
        session_row.addWidget(self.session_wpm, 1)
        session_row.addWidget(self.session_time, 1)

        main.addLayout(session_row)

        # ======================
        # TODAY
        # ======================

        today_header = QHBoxLayout()

        today_label = QLabel("TODAY")
        today_label.setObjectName("SectionLabel")

        today_line = QFrame()
        today_line.setObjectName("SectionDivider")

        today_header.addWidget(today_label)
        today_header.addWidget(today_line)

        main.addLayout(today_header)

        today_row = QHBoxLayout()
        today_row.setSpacing(24)

        self.today_recordings = MetricCard("Recordings")
        self.today_words = MetricCard("Words")
        self.today_wpm = MetricCard("Avg. WPM")
        self.today_time = MetricCard("Time")

        today_row.addWidget(self.today_recordings, 1)
        today_row.addWidget(self.today_words, 1)
        today_row.addWidget(self.today_wpm, 1)
        today_row.addWidget(self.today_time, 1)

        main.addLayout(today_row)

        main.addStretch()

        self.refresh()

    # --------------------------------------------------

    def on_engine_state(self, state):
        """
        Called whenever Hermes state changes.
        When transcription finishes, refresh stats.
        """

        if state == "IDLE":
            self.refresh()

    # --------------------------------------------------

    def refresh(self):

        session = self.engine.get_session_stats()
        today = self.engine.get_today_stats()

        self.session_recordings.set_value(session["recordings"])
        self.session_words.set_value(session["words"])
        self.session_wpm.set_value(session["avg_wpm"])
        self.session_time.set_value(session["duration_sec"])

        self.today_recordings.set_value(today["recordings"])
        self.today_words.set_value(today["words"])
        self.today_wpm.set_value(today["avg_wpm"])
        self.today_time.set_value(today["duration_sec"])