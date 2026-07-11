"""Numerical helpers for single-qubit calculations."""

from __future__ import annotations

import math
from typing import cast

import numpy as np
from numpy.typing import NDArray

ComplexVector = NDArray[np.complex128]
ComplexMatrix = NDArray[np.complex128]
RealVector = NDArray[np.float64]

DEFAULT_TOLERANCE = 1e-10

PAULI_X: ComplexMatrix = np.array([[0, 1], [1, 0]], dtype=np.complex128)
PAULI_Y: ComplexMatrix = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
PAULI_Z: ComplexMatrix = np.array([[1, 0], [0, -1]], dtype=np.complex128)
IDENTITY_2: ComplexMatrix = np.eye(2, dtype=np.complex128)


def normalize_state(vector: ComplexVector, tolerance: float = DEFAULT_TOLERANCE) -> ComplexVector:
    """Return a normalized two-component complex vector."""
    array = np.asarray(vector, dtype=np.complex128)
    if array.shape != (2,):
        msg = f"Qubit state must have shape (2,), got {array.shape}."
        raise ValueError(msg)
    if not np.all(np.isfinite(array)):
        msg = "Qubit state contains non-finite values."
        raise ValueError(msg)

    norm = float(np.linalg.norm(array))
    if norm <= tolerance:
        msg = "Qubit state norm must be non-zero."
        raise ValueError(msg)

    normalized = (array / norm).astype(np.complex128)
    normalized.setflags(write=False)
    return normalized


def probabilities_from_state(vector: ComplexVector) -> tuple[float, float]:
    """Return computational-basis probabilities for a normalized state."""
    p0 = float(abs(vector[0]) ** 2)
    p1 = float(abs(vector[1]) ** 2)
    total = p0 + p1
    if total == 0:
        return 0.0, 0.0
    return p0 / total, p1 / total


def bloch_vector_from_state(vector: ComplexVector) -> RealVector:
    """Convert a normalized pure state vector to Bloch coordinates."""
    alpha = vector[0]
    beta = vector[1]
    coherence = np.conjugate(alpha) * beta
    coords = np.array(
        [
            2.0 * float(np.real(coherence)),
            2.0 * float(np.imag(coherence)),
            float(abs(alpha) ** 2 - abs(beta) ** 2),
        ],
        dtype=np.float64,
    )
    coords[np.abs(coords) < DEFAULT_TOLERANCE] = 0.0
    coords.setflags(write=False)
    return coords


def theta_phi_from_bloch(vector: RealVector) -> tuple[float, float]:
    """Return polar angle theta and azimuth phi for a Bloch vector."""
    x, y, z = [float(value) for value in vector]
    radius = math.sqrt(x * x + y * y + z * z)
    if radius <= DEFAULT_TOLERANCE:
        return 0.0, 0.0
    theta = math.acos(max(-1.0, min(1.0, z / radius)))
    phi = math.atan2(y, x)
    if phi < 0:
        phi += 2.0 * math.pi
    return theta, phi


def rotation_unitary(axis: RealVector, angle: float) -> ComplexMatrix:
    """Return the SU(2) unitary for a rotation around an axis."""
    axis_array = np.asarray(axis, dtype=np.float64)
    norm = float(np.linalg.norm(axis_array))
    if axis_array.shape != (3,) or norm <= DEFAULT_TOLERANCE:
        msg = "Rotation axis must be a non-zero 3-vector."
        raise ValueError(msg)
    nx, ny, nz = axis_array / norm
    sigma = nx * PAULI_X + ny * PAULI_Y + nz * PAULI_Z
    unitary = (math.cos(angle / 2.0) * IDENTITY_2 - 1j * math.sin(angle / 2.0) * sigma).astype(
        np.complex128
    )
    return cast(ComplexMatrix, unitary)


def states_equal_up_to_global_phase(
    left: ComplexVector,
    right: ComplexVector,
    tolerance: float = DEFAULT_TOLERANCE,
) -> bool:
    """Return whether two states differ only by a physically irrelevant phase."""
    left_norm = normalize_state(left, tolerance)
    right_norm = normalize_state(right, tolerance)
    index = int(np.argmax(np.abs(right_norm)))
    if abs(right_norm[index]) <= tolerance:
        return bool(np.allclose(left_norm, right_norm, atol=tolerance))
    phase = left_norm[index] / right_norm[index]
    return bool(np.allclose(left_norm, phase * right_norm, atol=tolerance))


def clean_float(value: float, tolerance: float = DEFAULT_TOLERANCE) -> float:
    """Return zero for tiny floating-point residue."""
    return 0.0 if abs(value) < tolerance else value


def format_angle_pi(angle: float, tolerance: float = 1e-9) -> str:
    """Format an angle as a compact multiple of pi when practical."""
    if abs(angle) < tolerance:
        return "0"
    multiple = angle / math.pi
    candidates = {
        1.0: "pi",
        -1.0: "-pi",
        0.5: "pi/2",
        -0.5: "-pi/2",
        0.25: "pi/4",
        -0.25: "-pi/4",
        2.0: "2pi",
        -2.0: "-2pi",
    }
    for candidate, label in candidates.items():
        if abs(multiple - candidate) < tolerance:
            return label
    return f"{multiple:.3g}pi"
