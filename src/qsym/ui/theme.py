"""Qt and visualization themes for QSym."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from PySide6.QtGui import QPalette
from PySide6.QtWidgets import QApplication

ThemeName = Literal["dark", "light"]


@dataclass(frozen=True, slots=True)
class Theme:
    """Colors shared by Qt widgets and Matplotlib renderers."""

    name: ThemeName
    window: str
    window_text: str
    base: str
    alternate_base: str
    tooltip_base: str
    tooltip_text: str
    text: str
    button: str
    button_hover: str
    button_pressed: str
    button_disabled: str
    button_disabled_text: str
    border: str
    border_muted: str
    group_title: str
    highlight: str
    highlighted_text: str
    chart_background: str
    chart_grid: str
    chart_axis: str
    chart_tick: str
    sphere_wire: str
    sphere_axis: str
    sphere_origin: str
    state_arrow: str
    trajectory: str
    probability_zero: str
    probability_one: str


THEMES: dict[ThemeName, Theme] = {
    "dark": Theme(
        name="dark",
        window="#10131a",
        window_text="#eef3ff",
        base="#151922",
        alternate_base="#1e2430",
        tooltip_base="#eef3ff",
        tooltip_text="#10131a",
        text="#eef3ff",
        button="#202838",
        button_hover="#293348",
        button_pressed="#182032",
        button_disabled="#171c27",
        button_disabled_text="#768094",
        border="#334054",
        border_muted="#2c3443",
        group_title="#9fb0cc",
        highlight="#4cc9f0",
        highlighted_text="#0b0e13",
        chart_background="#151922",
        chart_grid="#2f3747",
        chart_axis="#778196",
        chart_tick="#d7dde8",
        sphere_wire="#445066",
        sphere_axis="#b8c1d6",
        sphere_origin="#eef3ff",
        state_arrow="#ffd166",
        trajectory="#06d6a0",
        probability_zero="#4cc9f0",
        probability_one="#f72585",
    ),
    "light": Theme(
        name="light",
        window="#f4f7fb",
        window_text="#1f2937",
        base="#ffffff",
        alternate_base="#e8edf5",
        tooltip_base="#1f2937",
        tooltip_text="#ffffff",
        text="#1f2937",
        button="#e6edf7",
        button_hover="#dbe7f5",
        button_pressed="#cad9ea",
        button_disabled="#eef1f6",
        button_disabled_text="#7a8699",
        border="#b8c4d6",
        border_muted="#cbd5e1",
        group_title="#53637a",
        highlight="#0077b6",
        highlighted_text="#ffffff",
        chart_background="#ffffff",
        chart_grid="#dbe3ef",
        chart_axis="#758195",
        chart_tick="#334155",
        sphere_wire="#9aa8ba",
        sphere_axis="#526173",
        sphere_origin="#1f2937",
        state_arrow="#d97706",
        trajectory="#00856f",
        probability_zero="#0077b6",
        probability_one="#c2417b",
    ),
}


def get_theme(name: ThemeName) -> Theme:
    """Return the configured theme by name."""
    return THEMES[name]


def apply_theme(app: QApplication, name: ThemeName) -> Theme:
    """Apply the selected theme to the Qt application and return its colors."""
    theme = get_theme(name)
    app.setStyle("Fusion")
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, theme.window)
    palette.setColor(QPalette.ColorRole.WindowText, theme.window_text)
    palette.setColor(QPalette.ColorRole.Base, theme.base)
    palette.setColor(QPalette.ColorRole.AlternateBase, theme.alternate_base)
    palette.setColor(QPalette.ColorRole.ToolTipBase, theme.tooltip_base)
    palette.setColor(QPalette.ColorRole.ToolTipText, theme.tooltip_text)
    palette.setColor(QPalette.ColorRole.Text, theme.text)
    palette.setColor(QPalette.ColorRole.Button, theme.button)
    palette.setColor(QPalette.ColorRole.ButtonText, theme.text)
    palette.setColor(QPalette.ColorRole.Highlight, theme.highlight)
    palette.setColor(QPalette.ColorRole.HighlightedText, theme.highlighted_text)
    app.setPalette(palette)
    app.setStyleSheet(
        f"""
        QWidget {{
            font-family: Segoe UI, Arial, sans-serif;
            font-size: 10pt;
        }}
        QPushButton {{
            background: {theme.button};
            border: 1px solid {theme.border};
            border-radius: 6px;
            padding: 7px 10px;
        }}
        QPushButton:hover {{
            background: {theme.button_hover};
            border-color: {theme.highlight};
        }}
        QPushButton:pressed {{
            background: {theme.button_pressed};
        }}
        QPushButton:disabled {{
            color: {theme.button_disabled_text};
            background: {theme.button_disabled};
            border-color: {theme.border_muted};
        }}
        QGroupBox {{
            border: 1px solid {theme.border_muted};
            border-radius: 8px;
            margin-top: 14px;
            padding: 10px;
        }}
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 4px;
            color: {theme.group_title};
        }}
        QComboBox, QDoubleSpinBox {{
            background: {theme.base};
            border: 1px solid {theme.border};
            border-radius: 5px;
            padding: 5px;
            color: {theme.text};
        }}
        QCheckBox {{
            color: {theme.text};
            spacing: 8px;
        }}
        QCheckBox::indicator {{
            width: 38px;
            height: 20px;
            border-radius: 10px;
            border: 1px solid {theme.border};
            background: {theme.alternate_base};
        }}
        QCheckBox::indicator:checked {{
            background: {theme.highlight};
            border-color: {theme.highlight};
        }}
        QLabel {{
            color: {theme.text};
        }}
        """
    )
    return theme


def apply_dark_theme(app: QApplication) -> None:
    """Apply a professional dark theme to the Qt application."""
    apply_theme(app, "dark")
