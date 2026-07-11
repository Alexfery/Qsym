"""Trajectory helpers for Bloch-sphere rendering."""

from __future__ import annotations

import numpy as np

from qsym.domain.math_utils import RealVector
from qsym.domain.qubit_state import QubitState


def vectors_from_states(states: list[QubitState]) -> list[RealVector]:
    """Return Bloch vectors from a sequence of states."""
    return [state.bloch_vector for state in states]


def stack_vectors(vectors: list[RealVector]) -> np.ndarray:
    """Stack vectors into an Nx3 array for plotting."""
    if not vectors:
        return np.empty((0, 3), dtype=np.float64)
    return np.vstack(vectors)
