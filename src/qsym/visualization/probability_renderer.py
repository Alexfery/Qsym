"""Renderer for measurement probabilities."""

from __future__ import annotations

from typing import Any


class ProbabilityRenderer:
    """Draw computational-basis probabilities on a Matplotlib axes."""

    def __init__(self, axes: Any) -> None:
        self._axes = axes

    def draw(self, probabilities: tuple[float, float]) -> None:
        """Redraw the probability chart."""
        self._axes.clear()
        self._axes.set_facecolor("#151922")
        labels = ["|0>", "|1>"]
        bars = self._axes.bar(labels, probabilities, color=["#4cc9f0", "#f72585"], width=0.55)
        self._axes.set_ylim(0.0, 1.0)
        self._axes.set_ylabel("Probability", color="#d7dde8")
        self._axes.tick_params(colors="#d7dde8")
        self._axes.spines["bottom"].set_color("#778196")
        self._axes.spines["left"].set_color("#778196")
        self._axes.spines["top"].set_visible(False)
        self._axes.spines["right"].set_visible(False)
        self._axes.grid(axis="y", color="#2f3747", alpha=0.7)
        for bar, probability in zip(bars, probabilities, strict=True):
            self._axes.text(
                bar.get_x() + bar.get_width() / 2,
                min(0.98, probability + 0.035),
                f"{probability:.3f}",
                ha="center",
                va="bottom",
                color="#eef3ff",
                fontsize=9,
            )
