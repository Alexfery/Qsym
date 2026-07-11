"""Dark Qt theme for QSym."""

from __future__ import annotations

from PySide6.QtGui import QPalette
from PySide6.QtWidgets import QApplication


def apply_dark_theme(app: QApplication) -> None:
    """Apply a professional dark theme to the Qt application."""
    app.setStyle("Fusion")
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, "#10131a")
    palette.setColor(QPalette.ColorRole.WindowText, "#eef3ff")
    palette.setColor(QPalette.ColorRole.Base, "#151922")
    palette.setColor(QPalette.ColorRole.AlternateBase, "#1e2430")
    palette.setColor(QPalette.ColorRole.ToolTipBase, "#eef3ff")
    palette.setColor(QPalette.ColorRole.ToolTipText, "#10131a")
    palette.setColor(QPalette.ColorRole.Text, "#eef3ff")
    palette.setColor(QPalette.ColorRole.Button, "#202838")
    palette.setColor(QPalette.ColorRole.ButtonText, "#eef3ff")
    palette.setColor(QPalette.ColorRole.Highlight, "#4cc9f0")
    palette.setColor(QPalette.ColorRole.HighlightedText, "#0b0e13")
    app.setPalette(palette)
    app.setStyleSheet(
        """
        QWidget {
            font-family: Segoe UI, Arial, sans-serif;
            font-size: 10pt;
        }
        QPushButton {
            background: #202838;
            border: 1px solid #334054;
            border-radius: 6px;
            padding: 7px 10px;
        }
        QPushButton:hover {
            background: #293348;
            border-color: #4cc9f0;
        }
        QPushButton:pressed {
            background: #182032;
        }
        QPushButton:disabled {
            color: #768094;
            background: #171c27;
            border-color: #252c3a;
        }
        QGroupBox {
            border: 1px solid #2c3443;
            border-radius: 8px;
            margin-top: 14px;
            padding: 10px;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 4px;
            color: #9fb0cc;
        }
        QComboBox, QDoubleSpinBox {
            background: #151922;
            border: 1px solid #334054;
            border-radius: 5px;
            padding: 5px;
            color: #eef3ff;
        }
        QLabel {
            color: #eef3ff;
        }
        """
    )
