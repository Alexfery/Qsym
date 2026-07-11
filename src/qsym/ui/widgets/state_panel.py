"""Current-state analysis panel."""

from __future__ import annotations

import math

from PySide6.QtWidgets import QGridLayout, QGroupBox, QLabel, QVBoxLayout, QWidget

from qsym.domain.qubit_state import QubitState


class StatePanel(QWidget):
    """Panel with ket, amplitudes, angles, coordinates, and measurement result."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._labels: dict[str, QLabel] = {}

        layout = QVBoxLayout(self)
        group = QGroupBox("State analysis")
        grid = QGridLayout(group)
        for row, key in enumerate(
            ["ket", "alpha", "beta", "theta", "phi", "x", "y", "z", "norm", "measurement"]
        ):
            title = QLabel(f"{key.capitalize()}:")
            value = QLabel("")
            value.setTextInteractionFlags(value.textInteractionFlags())
            self._labels[key] = value
            grid.addWidget(title, row, 0)
            grid.addWidget(value, row, 1)
        layout.addWidget(group)
        layout.addStretch(1)

    def update_state(self, state: QubitState, measurement: str | None = None) -> None:
        """Update all state labels."""
        theta, phi = state.theta_phi
        x, y, z = [float(value) for value in state.bloch_vector]
        self._labels["ket"].setText(state.ket_notation())
        self._labels["alpha"].setText(_format_complex(state.alpha))
        self._labels["beta"].setText(_format_complex(state.beta))
        self._labels["theta"].setText(f"{theta:.4f} rad / {math.degrees(theta):.2f} deg")
        self._labels["phi"].setText(f"{phi:.4f} rad / {math.degrees(phi):.2f} deg")
        self._labels["x"].setText(f"{x:.6f}")
        self._labels["y"].setText(f"{y:.6f}")
        self._labels["z"].setText(f"{z:.6f}")
        self._labels["norm"].setText(f"{state.norm:.12f}")
        self._labels["measurement"].setText(measurement or "None")


def _format_complex(value: complex) -> str:
    real = 0.0 if abs(value.real) < 1e-10 else value.real
    imag = 0.0 if abs(value.imag) < 1e-10 else value.imag
    return f"{real:.6f} {imag:+.6f}i"
