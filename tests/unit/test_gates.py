from __future__ import annotations

import math

import numpy as np
import pytest

from qsym.domain.gate_registry import GateRegistry
from qsym.domain.qubit_state import QubitState


def apply_gate(key: str, state: QubitState | None = None, angle: float | None = None) -> QubitState:
    registry = GateRegistry()
    gate = registry.get(key)
    return (state or QubitState.zero()).apply_unitary(gate.matrix(angle))


def assert_bloch(state: QubitState, expected: tuple[float, float, float]) -> None:
    np.testing.assert_allclose(state.bloch_vector, np.array(expected), atol=1e-10)


def test_pauli_x_maps_zero_to_one() -> None:
    state = apply_gate("X")

    assert state.ket_label() == "|1>"
    assert_bloch(state, (0.0, 0.0, -1.0))
    assert state.probabilities == pytest.approx((0.0, 1.0))


def test_hadamard_maps_zero_to_plus() -> None:
    state = apply_gate("H")

    assert state.ket_label() == "|+>"
    assert_bloch(state, (1.0, 0.0, 0.0))
    assert state.probabilities == pytest.approx((0.5, 0.5))


def test_two_hadamards_restore_zero() -> None:
    state = apply_gate("H")
    state = apply_gate("H", state)

    assert state.equal_up_to_global_phase(QubitState.zero())
    assert_bloch(state, (0.0, 0.0, 1.0))


def test_phase_gate_maps_plus_to_plus_i() -> None:
    plus = apply_gate("H")
    state = apply_gate("S", plus)

    assert state.ket_label() == "|+i>"
    assert_bloch(state, (0.0, 1.0, 0.0))
    assert state.probabilities == pytest.approx((0.5, 0.5))


@pytest.mark.parametrize("key", ["X", "Y", "Z"])
def test_pauli_operations_square_to_identity(key: str) -> None:
    state = apply_gate(key)
    state = apply_gate(key, state)

    assert state.equal_up_to_global_phase(QubitState.zero())
    assert_bloch(state, (0.0, 0.0, 1.0))


def test_fixed_phase_inverse_gates() -> None:
    plus = apply_gate("H")

    assert_bloch(apply_gate("Sdg", plus), (0.0, -1.0, 0.0))
    assert_bloch(apply_gate("T", plus), (math.sqrt(0.5), math.sqrt(0.5), 0.0))
    assert_bloch(apply_gate("Tdg", plus), (math.sqrt(0.5), -math.sqrt(0.5), 0.0))


@pytest.mark.parametrize(
    ("key", "angle", "expected"),
    [
        ("Rx", math.pi, (0.0, 0.0, -1.0)),
        ("Ry", math.pi, (0.0, 0.0, -1.0)),
        ("Rx", math.pi / 2, (0.0, -1.0, 0.0)),
        ("Ry", math.pi / 2, (1.0, 0.0, 0.0)),
    ],
)
def test_rotation_gates_from_zero(
    key: str,
    angle: float,
    expected: tuple[float, float, float],
) -> None:
    state = apply_gate(key, angle=angle)

    assert_bloch(state, expected)
    assert sum(state.probabilities) == pytest.approx(1.0)
    assert state.norm == pytest.approx(1.0)


@pytest.mark.parametrize(
    ("angle", "expected"),
    [
        (math.pi, (-1.0, 0.0, 0.0)),
        (math.pi / 2, (0.0, 1.0, 0.0)),
    ],
)
def test_rz_rotates_equatorial_state(angle: float, expected: tuple[float, float, float]) -> None:
    plus = apply_gate("H")
    state = apply_gate("Rz", plus, angle)

    assert_bloch(state, expected)
    assert state.probabilities == pytest.approx((0.5, 0.5))


def test_repeated_operations_do_not_drift_from_normalization() -> None:
    state = QubitState.zero()
    for _ in range(200):
        state = apply_gate("Rx", state, math.pi / 7)
        state = apply_gate("Ry", state, math.pi / 11)
        state = apply_gate("Rz", state, math.pi / 13)

    assert state.norm == pytest.approx(1.0)
    assert sum(state.probabilities) == pytest.approx(1.0)
