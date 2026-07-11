from __future__ import annotations

import math

import numpy as np
import pytest

from qsym.domain.qubit_state import QubitState


def assert_vector_close(actual: np.ndarray, expected: tuple[float, float, float]) -> None:
    np.testing.assert_allclose(actual, np.array(expected), atol=1e-10)


def test_initial_state_is_zero() -> None:
    state = QubitState.zero()

    assert state.ket_label() == "|0>"
    assert_vector_close(state.bloch_vector, (0.0, 0.0, 1.0))
    assert state.probabilities == pytest.approx((1.0, 0.0))


def test_invalid_state_vectors_are_rejected() -> None:
    with pytest.raises(ValueError, match="shape"):
        QubitState(np.array([1.0, 0.0, 0.0], dtype=np.complex128))

    with pytest.raises(ValueError, match="non-zero"):
        QubitState(np.array([0.0, 0.0], dtype=np.complex128))

    with pytest.raises(ValueError, match="non-finite"):
        QubitState(np.array([math.nan, 0.0], dtype=np.complex128))


def test_state_is_normalized() -> None:
    state = QubitState.from_amplitudes(2.0 + 0.0j, 0.0 + 0.0j)

    assert state.norm == pytest.approx(1.0)
    assert state.probabilities == pytest.approx((1.0, 0.0))


def test_global_phase_does_not_change_physical_observables() -> None:
    base = QubitState.from_amplitudes(1 / math.sqrt(2), 1 / math.sqrt(2))
    phased = QubitState(np.exp(1j * 0.734) * base.vector)

    np.testing.assert_allclose(base.bloch_vector, phased.bloch_vector, atol=1e-10)
    assert base.probabilities == pytest.approx(phased.probabilities)
    assert base.equal_up_to_global_phase(phased)
