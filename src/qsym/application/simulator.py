"""Application-level single-qubit simulator state."""

from __future__ import annotations

from qsym.application.commands import GateTransition
from qsym.application.history import HistoryEntry, HistoryStore
from qsym.domain.gate_registry import GateRegistry
from qsym.domain.measurement import MeasurementResult, MeasurementService, RandomSource
from qsym.domain.qubit_state import QubitState


class Simulator:
    """Owns qubit state, history, gates, and measurement."""

    def __init__(
        self,
        registry: GateRegistry | None = None,
        measurement_service: MeasurementService | None = None,
        rng: RandomSource | None = None,
    ) -> None:
        self.registry = registry or GateRegistry()
        self.measurement_service = measurement_service or MeasurementService(rng)
        self.history = HistoryStore()
        self._state = QubitState.zero()
        self.last_measurement: MeasurementResult | None = None

    @property
    def state(self) -> QubitState:
        """Return the current simulator state."""
        return self._state

    def apply_gate(self, gate_key: str, angle: float | None = None) -> GateTransition:
        """Apply a gate exactly and record the transition."""
        gate = self.registry.get(gate_key)
        before = self._state
        after = before.apply_unitary(gate.matrix(angle))
        label = gate.label(angle)
        entry = HistoryEntry(label=label, before=before, after=after)
        self.history.record(entry)
        self._state = after
        self.last_measurement = None
        return GateTransition(
            gate=gate,
            angle=angle,
            before=before,
            after=after,
            history_entry=entry,
        )

    def measure(self) -> MeasurementResult:
        """Measure and collapse the current state."""
        before = self._state
        result = self.measurement_service.measure(before)
        entry = HistoryEntry(
            label=f"Measure -> {result.bit}",
            before=before,
            after=result.collapsed_state,
            kind="measurement",
            measurement_result=result.bit,
        )
        self.history.record(entry)
        self._state = result.collapsed_state
        self.last_measurement = result
        return result

    def undo(self) -> bool:
        """Undo the latest transition."""
        entry = self.history.undo()
        if entry is None:
            return False
        self._state = entry.before
        self.last_measurement = None
        return True

    def redo(self) -> bool:
        """Redo the latest undone transition."""
        entry = self.history.redo()
        if entry is None:
            return False
        self._state = entry.after
        if entry.kind == "measurement" and entry.measurement_result is not None:
            self.last_measurement = MeasurementResult(
                entry.measurement_result,
                entry.after.probabilities[entry.measurement_result],
                entry.after,
            )
        else:
            self.last_measurement = None
        return True

    def reset(self) -> None:
        """Reset to |0> and clear history."""
        self._state = QubitState.zero()
        self.history.clear()
        self.last_measurement = None

    def timeline(self) -> str:
        """Return a readable gate-history timeline."""
        labels = self.history.labels()
        if not labels:
            return "|0>"
        return " -- ".join(["|0>", *labels])
