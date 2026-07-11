"""Renderer for measurement probabilities."""

from __future__ import annotations

from typing import Any

from qsym.ui.theme import Theme, get_theme


class ProbabilityRenderer:
    """Draw computational-basis probabilities on a Matplotlib axes."""

    def __init__(self, axes: Any, theme: Theme | None = None) -> None:
        self._axes = axes
        self._theme = theme or get_theme("dark")

    def set_theme(self, theme: Theme) -> None:
        """Update the renderer colors."""
        self._theme = theme

    def draw(self, probabilities: tuple[float, float]) -> None:
        """Redraw the probability chart."""
        self._axes.clear()
        self._axes.set_facecolor(self._theme.chart_background)
        self._axes.figure.set_facecolor(self._theme.window)
        labels = ["|0>", "|1>"]
        bars = self._axes.bar(
            labels,
            probabilities,
            color=[self._theme.probability_zero, self._theme.probability_one],
            width=0.55,
        )
        self._axes.set_ylim(0.0, 1.0)
        self._axes.set_ylabel("Probability", color=self._theme.chart_tick)
        self._axes.tick_params(colors=self._theme.chart_tick)
        self._axes.spines["bottom"].set_color(self._theme.chart_axis)
        self._axes.spines["left"].set_color(self._theme.chart_axis)
        self._axes.spines["top"].set_visible(False)
        self._axes.spines["right"].set_visible(False)
        self._axes.grid(axis="y", color=self._theme.chart_grid, alpha=0.7)
        for bar, probability in zip(bars, probabilities, strict=True):
            self._axes.text(
                bar.get_x() + bar.get_width() / 2,
                min(0.98, probability + 0.035),
                f"{probability:.3f}",
                ha="center",
                va="bottom",
                color=self._theme.text,
                fontsize=9,
            )
