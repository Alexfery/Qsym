from __future__ import annotations

import numpy as np

from qsym.application.animation_controller import AnimationController
from qsym.application.simulator import Simulator


def test_simulator_sequence_acceptance_path() -> None:
    simulator = Simulator()

    simulator.apply_gate("H")
    np.testing.assert_allclose(simulator.state.bloch_vector, [1.0, 0.0, 0.0], atol=1e-10)

    simulator.apply_gate("S")
    np.testing.assert_allclose(simulator.state.bloch_vector, [0.0, 1.0, 0.0], atol=1e-10)

    assert simulator.timeline().startswith("|0> -- H -- S")


def test_animation_uses_rotational_intermediate_states() -> None:
    simulator = Simulator()
    gate = simulator.registry.get("X")
    controller = AnimationController(frame_count=4)

    frames = controller.frames(gate, simulator.state)

    assert len(frames) == 5
    np.testing.assert_allclose(frames[0].state.bloch_vector, [0.0, 0.0, 1.0], atol=1e-10)
    np.testing.assert_allclose(frames[2].state.bloch_vector, [0.0, -1.0, 0.0], atol=1e-10)
    np.testing.assert_allclose(frames[-1].state.bloch_vector, [0.0, 0.0, -1.0], atol=1e-10)
