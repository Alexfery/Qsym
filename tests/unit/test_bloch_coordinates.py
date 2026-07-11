from __future__ import annotations

import math

import numpy as np
import pytest

from qsym.domain.qubit_state import QubitState


def test_theta_phi_for_canonical_states() -> None:
    zero = QubitState.zero()
    plus = QubitState.from_amplitudes(1 / math.sqrt(2), 1 / math.sqrt(2))
    plus_i = QubitState.from_amplitudes(1 / math.sqrt(2), 1j / math.sqrt(2))

    assert zero.theta_phi == pytest.approx((0.0, 0.0))
    assert plus.theta_phi == pytest.approx((math.pi / 2, 0.0))
    assert plus_i.theta_phi == pytest.approx((math.pi / 2, math.pi / 2))


def test_bloch_vector_lies_on_surface_for_pure_states() -> None:
    state = QubitState.from_amplitudes(0.3 + 0.2j, -0.4 + 0.8j)

    assert np.linalg.norm(state.bloch_vector) == pytest.approx(1.0)
