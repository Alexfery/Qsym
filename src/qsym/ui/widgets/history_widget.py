"""Gate-history timeline widget."""

from __future__ import annotations

from PySide6.QtWidgets import QGroupBox, QLabel, QVBoxLayout, QWidget


class HistoryWidget(QWidget):
    """Display the ordered gate sequence."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        layout = QVBoxLayout(self)
        group = QGroupBox("Gate history")
        group_layout = QVBoxLayout(group)
        self._label = QLabel("|0>")
        self._label.setWordWrap(True)
        group_layout.addWidget(self._label)
        layout.addWidget(group)

    def update_timeline(self, timeline: str) -> None:
        """Update the timeline text."""
        self._label.setText(timeline)
