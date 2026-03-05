from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel
from hermes.ui.components.metric_card import MetricCard


class HomePage(QWidget):

    def __init__(self):
        super().__init__()

        main = QVBoxLayout(self)
        main.setContentsMargins(24, 24, 24, 24)
        main.setSpacing(24)

        title = QLabel("Overview")
        title.setObjectName("PageTitle")

        main.addWidget(title)

        # SESSION SECTION
        session_label = QLabel("SESSION")
        session_label.setObjectName("SectionLabel")
        main.addWidget(session_label)

        session_row = QHBoxLayout()

        self.session_recordings = MetricCard("Recordings")
        self.session_words = MetricCard("Words")
        self.session_wpm = MetricCard("Avg. WPM")
        self.session_time = MetricCard("Time")

        session_row.addWidget(self.session_recordings)
        session_row.addWidget(self.session_words)
        session_row.addWidget(self.session_wpm)
        session_row.addWidget(self.session_time)

        main.addLayout(session_row)

        # TODAY SECTION
        today_label = QLabel("TODAY")
        today_label.setObjectName("SectionLabel")
        main.addWidget(today_label)

        today_row = QHBoxLayout()

        self.today_recordings = MetricCard("Recordings")
        self.today_words = MetricCard("Words")
        self.today_wpm = MetricCard("Avg. WPM")
        self.today_time = MetricCard("Time")

        today_row.addWidget(self.today_recordings)
        today_row.addWidget(self.today_words)
        today_row.addWidget(self.today_wpm)
        today_row.addWidget(self.today_time)

        main.addLayout(today_row)

        main.addStretch()