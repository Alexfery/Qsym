from __future__ import annotations

from qsym.domain.measurement import MeasurementService
from qsym.domain.qubit_state import QubitState


class StubRng:
    def __init__(self, value: float) -> None:
        self.value = value

    def random(self) -> float:
        return self.value


def test_measurement_collapses_to_zero() -> None:
    service = MeasurementService(StubRng(0.1))
    state = QubitState.from_amplitudes(0.8, 0.6)

    result = service.measure(state)

    assert result.bit == 0
    assert result.collapsed_state.equal_up_to_global_phase(QubitState.zero())


def test_measurement_collapses_to_one() -> None:
    service = MeasurementService(StubRng(0.99))
    state = QubitState.from_amplitudes(0.8, 0.6)

    result = service.measure(state)

    assert result.bit == 1
    assert result.collapsed_state.equal_up_to_global_phase(QubitState.one())
