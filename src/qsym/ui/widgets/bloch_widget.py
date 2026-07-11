"""Qt widget embedding the Bloch-sphere Matplotlib renderer."""

from __future__ import annotations

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtWidgets import QVBoxLayout, QWidget

from qsym.domain.math_utils import RealVector
from qsym.domain.qubit_state import QubitState
from qsym.ui.theme import Theme
from qsym.visualization.bloch_renderer import BlochRenderer


class BlochWidget(QWidget):
    """Interactive Bloch-sphere view."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._figure = Figure(figsize=(6, 6), dpi=100)
        self._canvas = FigureCanvas(self._figure)
        self._axes = self._figure.add_subplot(111, projection="3d")
        self._renderer = BlochRenderer(self._axes)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self._canvas)

    def set_theme(self, theme: Theme) -> None:
        """Apply visualization colors."""
        self._renderer.set_theme(theme)
        self._figure.set_facecolor(theme.window)
        self._canvas.draw_idle()

    def update_state(self, state: QubitState, trajectory: list[RealVector] | None = None) -> None:
        """Update the displayed state."""
        self._renderer.draw(state, trajectory)
        self._canvas.draw_idle()
