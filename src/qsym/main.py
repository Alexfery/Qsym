"""Application startup for QSym."""

from __future__ import annotations

import logging
import sys

from PySide6.QtWidgets import QApplication

from qsym.infrastructure.logging_config import configure_logging
from qsym.ui.main_window import MainWindow
from qsym.ui.theme import apply_dark_theme


def main() -> int:
    """Start the QSym desktop application."""
    configure_logging()
    logging.getLogger(__name__).info("Starting QSym")

    app = QApplication(sys.argv)
    app.setApplicationName("QSym")
    app.setOrganizationName("QSym")
    apply_dark_theme(app)

    window = MainWindow()
    window.show()
    return int(app.exec())
