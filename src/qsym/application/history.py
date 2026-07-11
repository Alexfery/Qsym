"""Snapshot-based simulator history."""

from __future__ import annotations

from dataclasses import dataclass

from qsym.domain.qubit_state import QubitState


@dataclass(frozen=True, slots=True)
class HistoryEntry:
    """A state transition recorded in simulator history."""

    label: str
    before: QubitState
    after: QubitState
    kind: str = "gate"
    measurement_result: int | None = None


class HistoryStore:
    """Undo/redo store for simulator transitions."""

    def __init__(self) -> None:
        self._done: list[HistoryEntry] = []
        self._undone: list[HistoryEntry] = []

    @property
    def done(self) -> tuple[HistoryEntry, ...]:
        """Completed transitions."""
        return tuple(self._done)

    @property
    def undone(self) -> tuple[HistoryEntry, ...]:
        """Transitions available for redo."""
        return tuple(self._undone)

    def record(self, entry: HistoryEntry) -> None:
        """Record a new transition and clear redo history."""
        self._done.append(entry)
        self._undone.clear()

    def undo(self) -> HistoryEntry | None:
        """Move the latest transition to redo history."""
        if not self._done:
            return None
        entry = self._done.pop()
        self._undone.append(entry)
        return entry

    def redo(self) -> HistoryEntry | None:
        """Restore the latest undone transition."""
        if not self._undone:
            return None
        entry = self._undone.pop()
        self._done.append(entry)
        return entry

    def clear(self) -> None:
        """Clear all history."""
        self._done.clear()
        self._undone.clear()

    def labels(self) -> list[str]:
        """Return display labels for the completed timeline."""
        return [entry.label for entry in self._done]
