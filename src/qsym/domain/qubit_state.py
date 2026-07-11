"""Immutable pure single-qubit state value object."""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from qsym.domain.math_utils import (
    ComplexMatrix,
    ComplexVector,
    RealVector,
    bloch_vector_from_state,
    clean_float,
    normalize_state,
    probabilities_from_state,
    states_equal_up_to_global_phase,
    theta_phi_from_bloch,
)


@dataclass(frozen=True, slots=True)
class QubitState:
    """Normalized pure state alpha|0> + beta|1>."""

    vector: ComplexVector

    def __post_init__(self) -> None:
        normalized = normalize_state(self.vector)
        object.__setattr__(self, "vector", normalized)

    @classmethod
    def zero(cls) -> QubitState:
        """Return the computational basis state |0>."""
        return cls(np.array([1.0 + 0.0j, 0.0 + 0.0j], dtype=np.complex128))

    @classmethod
    def one(cls) -> QubitState:
        """Return the computational basis state |1>."""
        return cls(np.array([0.0 + 0.0j, 1.0 + 0.0j], dtype=np.complex128))

    @classmethod
    def from_amplitudes(cls, alpha: complex, beta: complex) -> QubitState:
        """Create a state from alpha and beta amplitudes."""
        return cls(np.array([alpha, beta], dtype=np.complex128))

    @property
    def alpha(self) -> complex:
        """Amplitude of |0>."""
        return complex(self.vector[0])

    @property
    def beta(self) -> complex:
        """Amplitude of |1>."""
        return complex(self.vector[1])

    @property
    def norm(self) -> float:
        """Euclidean norm of the state vector."""
        return float(np.linalg.norm(self.vector))

    @property
    def probabilities(self) -> tuple[float, float]:
        """Return P(0), P(1)."""
        return probabilities_from_state(self.vector)

    @property
    def bloch_vector(self) -> RealVector:
        """Return the Bloch coordinates x, y, z."""
        return bloch_vector_from_state(self.vector)

    @property
    def theta_phi(self) -> tuple[float, float]:
        """Return Bloch polar and azimuth angles in radians."""
        return theta_phi_from_bloch(self.bloch_vector)

    def apply_unitary(self, matrix: ComplexMatrix) -> QubitState:
        """Apply a 2x2 unitary matrix and return the resulting state."""
        unitary = np.asarray(matrix, dtype=np.complex128)
        if unitary.shape != (2, 2):
            msg = f"Gate matrix must have shape (2, 2), got {unitary.shape}."
            raise ValueError(msg)
        return QubitState(unitary @ self.vector)

    def equal_up_to_global_phase(self, other: QubitState, tolerance: float = 1e-10) -> bool:
        """Return whether this state is physically equivalent to another."""
        return states_equal_up_to_global_phase(self.vector, other.vector, tolerance)

    def ket_label(self) -> str:
        """Return a compact human-readable ket approximation."""
        x, y, z = [float(value) for value in self.bloch_vector]
        if math.isclose(z, 1.0, abs_tol=1e-9):
            return "|0>"
        if math.isclose(z, -1.0, abs_tol=1e-9):
            return "|1>"
        if math.isclose(x, 1.0, abs_tol=1e-9):
            return "|+>"
        if math.isclose(x, -1.0, abs_tol=1e-9):
            return "|->"
        if math.isclose(y, 1.0, abs_tol=1e-9):
            return "|+i>"
        if math.isclose(y, -1.0, abs_tol=1e-9):
            return "|-i>"
        return "|psi>"

    def ket_notation(self) -> str:
        """Return formatted state-vector notation."""
        alpha = _format_complex(self.alpha)
        beta = _format_complex(self.beta)
        return f"|psi> = ({alpha})|0> + ({beta})|1>"


def _format_complex(value: complex) -> str:
    real = clean_float(float(value.real))
    imag = clean_float(float(value.imag))
    if imag == 0.0:
        return f"{real:.4g}"
    if real == 0.0:
        return f"{imag:.4g}i"
    sign = "+" if imag >= 0 else "-"
    return f"{real:.4g} {sign} {abs(imag):.4g}i"
