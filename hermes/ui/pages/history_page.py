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
        main.setContentsMargins(40, 24, 40, 30)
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
        self.list_widget.currentItemChanged.connect(
            self.load_selected_transcript
        )

        main.addWidget(self.list_widget, 1)

        # =========================
        # EDITOR
        # =========================

        self.editor = QTextEdit()

        main.addWidget(self.editor, 2)

        # =========================
        # ACTION BUTTONS
        # =========================

        actions = QHBoxLayout()

        self.copy_btn = QPushButton("Copy Text")
        self.copy_btn.clicked.connect(self.copy_text)

        self.delete_btn = QPushButton("Delete Selected")
        self.delete_btn.clicked.connect(self.delete_selected)

        self.clear_btn = QPushButton("Clear History")
        self.clear_btn.clicked.connect(self.clear_history)

        actions.addWidget(self.copy_btn)
        actions.addWidget(self.delete_btn)
        actions.addStretch()
        actions.addWidget(self.clear_btn)

        main.addLayout(actions)

        self.refresh()

    def refresh(self):

        self.list_widget.clear()

        entries = self.history.get_all()

        for entry in reversed(entries):

            preview = entry["text"][:80].replace("\n", " ")

            item = QListWidgetItem(
                f"{entry['timestamp']}\n{preview}"
            )

            item.setData(Qt.UserRole, entry)

            self.list_widget.addItem(item)

    def filter_history(self, text):

        text = text.lower()

        for i in range(self.list_widget.count()):

            item = self.list_widget.item(i)

            item.setHidden(text not in item.text().lower())

    def load_selected_transcript(self, item):

        if not item:
            return

        entry = item.data(Qt.UserRole)

        self.editor.setPlainText(entry["text"])

    def copy_text(self):

        text = self.editor.toPlainText()

        if text:
            pyperclip.copy(text)

    def delete_selected(self):

        item = self.list_widget.currentItem()

        if not item:
            return

        confirm = QMessageBox.question(
            self,
            "Delete Transcript",
            "Delete this transcript?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm != QMessageBox.Yes:
            return

        entry = item.data(Qt.UserRole)

        self.history.delete(entry["timestamp"])

        self.refresh()
        self.editor.clear()

    def clear_history(self):

        confirm = QMessageBox.warning(
            self,
            "Clear History",
            "Delete ALL transcripts?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm != QMessageBox.Yes:
            return

        self.history.clear()

        self.refresh()
        self.editor.clear()