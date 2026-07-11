"""Qt widget for measurement probabilities."""

from __future__ import annotations

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtWidgets import QVBoxLayout, QWidget

from qsym.ui.theme import Theme
from qsym.visualization.probability_renderer import ProbabilityRenderer


class ProbabilityWidget(QWidget):
    """Probability bar chart widget."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._figure = Figure(figsize=(3.2, 2.2), dpi=100)
        self._canvas = FigureCanvas(self._figure)
        self._axes = self._figure.add_subplot(111)
        self._renderer = ProbabilityRenderer(self._axes)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self._canvas)

    def set_theme(self, theme: Theme) -> None:
        """Apply visualization colors."""
        self._renderer.set_theme(theme)
        self._figure.set_facecolor(theme.window)
        self._canvas.draw_idle()

    def update_probabilities(self, probabilities: tuple[float, float]) -> None:
        """Update the probability chart."""
        self._renderer.draw(probabilities)
        self._figure.tight_layout()
        self._canvas.draw_idle()
