"""Command result value objects used by the simulator."""

from __future__ import annotations

from dataclasses import dataclass

from qsym.application.history import HistoryEntry
from qsym.domain.gates import Gate
from qsym.domain.qubit_state import QubitState


@dataclass(frozen=True, slots=True)
class GateTransition:
    """Result of applying a gate."""

    gate: Gate
    angle: float | None
    before: QubitState
    after: QubitState
    history_entry: HistoryEntry
