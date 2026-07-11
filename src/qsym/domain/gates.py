"""Single-qubit gate definitions."""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass

import numpy as np

from qsym.domain.math_utils import ComplexMatrix, RealVector, rotation_unitary

MatrixFactory = Callable[[float | None], ComplexMatrix]


@dataclass(frozen=True, slots=True)
class Gate:
    """Metadata and matrix factory for a single-qubit gate."""

    key: str
    display_name: str
    description: str
    matrix_factory: MatrixFactory
    axis: RealVector | None = None
    rotation_angle: float | None = None
    parameterized: bool = False
    explanation: str = ""

    def matrix(self, angle: float | None = None) -> ComplexMatrix:
        """Return the exact unitary matrix for this gate."""
        if self.parameterized and angle is None:
            msg = f"Gate {self.display_name} requires an angle."
            raise ValueError(msg)
        return self.matrix_factory(angle)

    def animation_matrix(self, fraction: float, angle: float | None = None) -> ComplexMatrix:
        """Return a fractional unitary for physically meaningful animation."""
        bounded = min(1.0, max(0.0, fraction))
        if self.axis is None:
            return np.eye(2, dtype=np.complex128)
        total_angle = angle if self.parameterized else self.rotation_angle
        if total_angle is None:
            return np.eye(2, dtype=np.complex128)
        return rotation_unitary(self.axis, bounded * total_angle)

    def label(self, angle: float | None = None) -> str:
        """Return a history label for this gate."""
        if self.parameterized:
            value = 0.0 if angle is None else angle
            return f"{self.display_name}({value:.4g} rad)"
        return self.display_name


def fixed_matrix(matrix: ComplexMatrix) -> MatrixFactory:
    """Return a matrix factory for a fixed gate."""

    def factory(_angle: float | None = None) -> ComplexMatrix:
        return matrix.copy()

    return factory


def rotation_factory(axis: RealVector) -> MatrixFactory:
    """Return a matrix factory for a parameterized rotation gate."""

    def factory(angle: float | None = None) -> ComplexMatrix:
        if angle is None:
            msg = "Parameterized rotation requires an angle."
            raise ValueError(msg)
        return rotation_unitary(axis, angle)

    return factory


IDENTITY_GATE: ComplexMatrix = np.eye(2, dtype=np.complex128)
X: ComplexMatrix = np.array([[0, 1], [1, 0]], dtype=np.complex128)
Y: ComplexMatrix = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
Z: ComplexMatrix = np.array([[1, 0], [0, -1]], dtype=np.complex128)
H: ComplexMatrix = (1 / math.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=np.complex128)
S: ComplexMatrix = np.array([[1, 0], [0, 1j]], dtype=np.complex128)
SDG: ComplexMatrix = np.array([[1, 0], [0, -1j]], dtype=np.complex128)
T: ComplexMatrix = np.array([[1, 0], [0, np.exp(1j * math.pi / 4)]], dtype=np.complex128)
TDG: ComplexMatrix = np.array([[1, 0], [0, np.exp(-1j * math.pi / 4)]], dtype=np.complex128)

AXIS_X: RealVector = np.array([1.0, 0.0, 0.0], dtype=np.float64)
AXIS_Y: RealVector = np.array([0.0, 1.0, 0.0], dtype=np.float64)
AXIS_Z: RealVector = np.array([0.0, 0.0, 1.0], dtype=np.float64)
AXIS_H: RealVector = np.array([1.0, 0.0, 1.0], dtype=np.float64) / math.sqrt(2)


def default_gates() -> list[Gate]:
    """Create the default single-qubit gate catalog."""
    return [
        Gate(
            "I",
            "I",
            "Identity gate",
            fixed_matrix(IDENTITY_GATE),
            explanation="Leaves the state unchanged.",
        ),
        Gate("X", "X", "Pauli-X bit flip", fixed_matrix(X), AXIS_X, math.pi),
        Gate("Y", "Y", "Pauli-Y rotation", fixed_matrix(Y), AXIS_Y, math.pi),
        Gate("Z", "Z", "Pauli-Z phase flip", fixed_matrix(Z), AXIS_Z, math.pi),
        Gate("H", "H", "Hadamard superposition gate", fixed_matrix(H), AXIS_H, math.pi),
        Gate("S", "S", "Phase gate", fixed_matrix(S), AXIS_Z, math.pi / 2),
        Gate("Sdg", "Sdg", "Inverse phase gate", fixed_matrix(SDG), AXIS_Z, -math.pi / 2),
        Gate("T", "T", "T phase gate", fixed_matrix(T), AXIS_Z, math.pi / 4),
        Gate("Tdg", "Tdg", "Inverse T gate", fixed_matrix(TDG), AXIS_Z, -math.pi / 4),
        Gate("Rx", "Rx", "Rotation around X", rotation_factory(AXIS_X), AXIS_X, parameterized=True),
        Gate("Ry", "Ry", "Rotation around Y", rotation_factory(AXIS_Y), AXIS_Y, parameterized=True),
        Gate("Rz", "Rz", "Rotation around Z", rotation_factory(AXIS_Z), AXIS_Z, parameterized=True),
    ]
