"""Matplotlib renderer for the Bloch sphere."""

from __future__ import annotations

from typing import Any

import numpy as np

from qsym.domain.math_utils import RealVector
from qsym.domain.qubit_state import QubitState
from qsym.ui.theme import Theme, get_theme
from qsym.visualization.trajectory import stack_vectors


class BlochRenderer:
    """Draw a Bloch sphere, state arrow, and active trajectory."""

    def __init__(self, axes: Any, theme: Theme | None = None) -> None:
        self._axes = axes
        self._theme = theme or get_theme("dark")
        self._elev = 24.0
        self._azim = 38.0

    def set_theme(self, theme: Theme) -> None:
        """Update the renderer colors."""
        self._theme = theme

    def set_camera(self, elev: float, azim: float) -> None:
        """Set camera angles in degrees."""
        self._elev = elev
        self._azim = azim

    def draw(self, state: QubitState, trajectory: list[RealVector] | None = None) -> None:
        """Redraw the full Bloch sphere."""
        self._axes.clear()
        self._configure_axes()
        self._draw_sphere()
        self._draw_axes()
        self._draw_labels()
        self._draw_state_arrow(state.bloch_vector)
        if trajectory:
            self._draw_trajectory(trajectory)

    def _configure_axes(self) -> None:
        self._axes.set_facecolor(self._theme.window)
        self._axes.figure.set_facecolor(self._theme.window)
        self._axes.set_xlim(-1.15, 1.15)
        self._axes.set_ylim(-1.15, 1.15)
        self._axes.set_zlim(-1.15, 1.15)
        self._axes.set_box_aspect((1, 1, 1))
        self._axes.view_init(elev=self._elev, azim=self._azim)
        self._axes.set_xlabel("x", color=self._theme.chart_tick, labelpad=6)
        self._axes.set_ylabel("y", color=self._theme.chart_tick, labelpad=6)
        self._axes.set_zlabel("z", color=self._theme.chart_tick, labelpad=6)
        self._axes.tick_params(colors=self._theme.chart_axis, labelsize=8)
        for axis in (self._axes.xaxis, self._axes.yaxis, self._axes.zaxis):
            axis.pane.set_facecolor((0.06, 0.07, 0.1, 0.0))
            axis.pane.set_edgecolor(self._theme.border_muted)

    def _draw_sphere(self) -> None:
        u = np.linspace(0, 2 * np.pi, 48)
        v = np.linspace(0, np.pi, 24)
        x = np.outer(np.cos(u), np.sin(v))
        y = np.outer(np.sin(u), np.sin(v))
        z = np.outer(np.ones_like(u), np.cos(v))
        self._axes.plot_wireframe(
            x,
            y,
            z,
            color=self._theme.sphere_wire,
            linewidth=0.45,
            alpha=0.55,
        )

    def _draw_axes(self) -> None:
        axis_color = self._theme.sphere_axis
        self._axes.plot([-1.08, 1.08], [0, 0], [0, 0], color=axis_color, linewidth=1.0)
        self._axes.plot([0, 0], [-1.08, 1.08], [0, 0], color=axis_color, linewidth=1.0)
        self._axes.plot([0, 0], [0, 0], [-1.08, 1.08], color=axis_color, linewidth=1.0)
        self._axes.scatter([0], [0], [0], color=self._theme.sphere_origin, s=20)

    def _draw_labels(self) -> None:
        labels = [
            ("|0>", (0, 0, 1.12)),
            ("|1>", (0, 0, -1.12)),
            ("|+>", (1.12, 0, 0)),
            ("|->", (-1.12, 0, 0)),
            ("|+i>", (0, 1.12, 0)),
            ("|-i>", (0, -1.12, 0)),
        ]
        for text, (x, y, z) in labels:
            self._axes.text(
                x,
                y,
                z,
                text,
                color=self._theme.text,
                ha="center",
                va="center",
                fontsize=9,
            )

    def _draw_state_arrow(self, vector: RealVector) -> None:
        x, y, z = [float(value) for value in vector]
        self._axes.quiver(
            0,
            0,
            0,
            x,
            y,
            z,
            color=self._theme.state_arrow,
            linewidth=3.0,
            arrow_length_ratio=0.12,
            normalize=False,
        )
        self._axes.scatter([x], [y], [z], color=self._theme.state_arrow, s=42)

    def _draw_trajectory(self, trajectory: list[RealVector]) -> None:
        points = stack_vectors(trajectory)
        if points.shape[0] < 2:
            return
        self._axes.plot(
            points[:, 0],
            points[:, 1],
            points[:, 2],
            color=self._theme.trajectory,
            linewidth=2.0,
            alpha=0.95,
        )
