from __future__ import annotations

from qsym.application.simulator import Simulator
from qsym.domain.measurement import MeasurementService
from qsym.domain.qubit_state import QubitState


class StubRng:
    def __init__(self, value: float) -> None:
        self.value = value

    def random(self) -> float:
        return self.value


def test_undo_and_redo_restore_states() -> None:
    simulator = Simulator()
    simulator.apply_gate("H")
    plus = simulator.state
    simulator.apply_gate("X")

    assert simulator.undo()
    assert simulator.state.equal_up_to_global_phase(plus)
    assert simulator.redo()
    expected = plus.apply_unitary(simulator.registry.get("X").matrix())
    assert simulator.state.equal_up_to_global_phase(expected)


def test_reset_clears_history() -> None:
    simulator = Simulator()
    simulator.apply_gate("H")

    simulator.reset()

    assert simulator.state.equal_up_to_global_phase(QubitState.zero())
    assert simulator.timeline() == "|0>"


def test_measurement_participates_in_history() -> None:
    simulator = Simulator(measurement_service=MeasurementService(StubRng(0.99)))
    simulator.apply_gate("H")
    simulator.measure()

    assert simulator.state.equal_up_to_global_phase(QubitState.one())
    assert "Measure -> 1" in simulator.timeline()
    assert simulator.undo()
    assert simulator.state.ket_label() == "|+>"
    assert simulator.redo()
    assert simulator.state.ket_label() == "|1>"
