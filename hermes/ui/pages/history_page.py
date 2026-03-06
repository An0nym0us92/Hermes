from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QTextEdit,
    QPushButton,
    QListWidget,
    QListWidgetItem,
    QMessageBox
)

from PySide6.QtCore import Qt
import pyperclip


class HistoryPage(QWidget):

    def __init__(self, history_manager):
        super().__init__()

        self.history = history_manager

        main = QVBoxLayout(self)
        main.setContentsMargins(40, 20, 40, 20)   # moved content UP
        main.setSpacing(16)

        # =========================
        # TITLE
        # =========================

        title = QLabel("History")
        title.setObjectName("PageTitle")
        main.addWidget(title)

        # =========================
        # SEARCH
        # =========================

        self.search = QLineEdit()
        self.search.setPlaceholderText("Search transcripts...")
        self.search.textChanged.connect(self.filter_history)

        main.addWidget(self.search)

        # =========================
        # HISTORY LIST
        # =========================

        self.list_widget = QListWidget()
        self.list_widget.setMinimumHeight(170)
        self.list_widget.currentItemChanged.connect(
            self.load_selected_transcript
        )

        main.addWidget(self.list_widget)

        # =========================
        # EDITOR
        # =========================

        self.editor = QTextEdit()
        self.editor.setMinimumHeight(170)

        main.addWidget(self.editor)

        # =========================
        # ACTION BUTTONS
        # =========================

        buttons = QHBoxLayout()

        self.copy_btn = QPushButton("Copy Text")
        self.copy_btn.clicked.connect(self.copy_text)

        self.delete_btn = QPushButton("Delete Selected")
        self.delete_btn.clicked.connect(self.delete_selected)

        self.clear_btn = QPushButton("Clear All History")
        self.clear_btn.clicked.connect(self.clear_history)

        buttons.addWidget(self.copy_btn)
        buttons.addWidget(self.delete_btn)
        buttons.addStretch()
        buttons.addWidget(self.clear_btn)

        main.addLayout(buttons)

        self.refresh()

    # ====================================
    # LOAD HISTORY
    # ====================================

    def refresh(self):

        self.list_widget.clear()

        entries = self.history.get_all()

        for entry in reversed(entries):

            timestamp = entry["timestamp"]
            text = entry["text"]

            preview = text[:90].replace("\n", " ")

            item = QListWidgetItem(
                f"{timestamp}\n{preview}"
            )

            item.setData(Qt.UserRole, entry)

            self.list_widget.addItem(item)

    # ====================================
    # SEARCH
    # ====================================

    def filter_history(self, text):

        text = text.lower()

        for i in range(self.list_widget.count()):

            item = self.list_widget.item(i)

            visible = text in item.text().lower()

            item.setHidden(not visible)

    # ====================================
    # LOAD SELECTED
    # ====================================

    def load_selected_transcript(self, item):

        if not item:
            return

        entry = item.data(Qt.UserRole)

        self.editor.setPlainText(entry["text"])

    # ====================================
    # COPY TEXT
    # ====================================

    def copy_text(self):

        text = self.editor.toPlainText()

        if text:
            pyperclip.copy(text)

    # ====================================
    # DELETE SINGLE
    # ====================================

    def delete_selected(self):

        item = self.list_widget.currentItem()

        if not item:
            return

        reply = QMessageBox.question(
            self,
            "Delete Transcript",
            "Delete this transcript?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply != QMessageBox.Yes:
            return

        entry = item.data(Qt.UserRole)

        self.history.delete(entry["timestamp"])

        self.refresh()
        self.editor.clear()

    # ====================================
    # CLEAR HISTORY
    # ====================================

    def clear_history(self):

        reply = QMessageBox.warning(
            self,
            "Clear History",
            "This will permanently delete ALL transcripts.\n\nContinue?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply != QMessageBox.Yes:
            return

        self.history.clear()

        self.refresh()
        self.editor.clear()